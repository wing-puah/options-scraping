"""The focus briefing: one page of context on the few names the operator follows.

    python3 -m scripts.briefing_page.build            # writes site/briefing.html
    python3 -m scripts.briefing_page.build --refresh  # re-read earlier sessions too
    make briefing

Price, trend, flow, option cost and earnings are computed for every name, every
session, from yfinance closes and the Drive flow files. No model is called. The
written analysis names only about ten tickers a day, so its market read and each
name's newest note are shown with their own dates.

The page is descriptive. It prints no forecast, no trade and no play outcome.
"Call-heavy" is a count of premium, not a bullish call: Barchart's feed rarely
says who bought. ANT is Anthropic, which makes the model that writes the notes.

Reads Drive, the AnalysisClaude tab and yfinance. Writes site/briefing.html and
a cache of earlier sessions' rollups under backtests/briefing/.
"""
from __future__ import annotations

import argparse
import csv
import html
import io
import math
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lib.parsing import to_float  # noqa: E402

PAGE_NAME = "briefing.html"
CACHE = ROOT / "backtests" / "briefing"
WATCH_CSV = ROOT / "backtests" / "regime_watch" / "history.csv"
MACRO_YML = ROOT / "config" / "macro-events.yml"
ASSETS = ROOT / "scripts" / "study_charts" / "assets"

FOCUS = (("NVDA", "Nvidia"), ("GOOGL", "Alphabet"), ("SMH", "Semiconductor ETF"),
         ("TSM", "TSMC"), ("GLD", "Gold ETF"), ("ANT", "Anthropic"))
MARKET = (("SPY", "S&P 500"), ("QQQ", "Nasdaq 100"), ("^VIX", "VIX"))
ALIASES = {"GOOGL": ("GOOGL", "GOOG")}
FLOW_SESSIONS = 5
CALL_HEAVY, PUT_HEAVY = 0.65, 0.35
FINANCING = 0.50
IV_CHEAP, IV_RICH = 0.25, 0.75
IV_MIN_SESSIONS = 120                # a percentile of a shorter history says little
BIG_MOVE = 2.0                       # times the usual daily move
EARNINGS_NEAR = 65                   # the longest call spread the operator buys
NOTE_FRESH = 5                       # sessions
MACRO_DAYS = 21
DASH = "—"


# ── pure reads ────────────────────────────────────────────────────────────────

def price_stats(closes: list[tuple[str, float]]) -> dict | None:
    """Last close, changes, averages and the usual daily move. Oldest first."""
    if not closes:
        return None
    px = [c for _d, c in closes]

    def chg(n):
        return px[-1] / px[-1 - n] - 1 if len(px) > n else None

    def sma(n, back=0):
        end = len(px) - back
        return statistics.fmean(px[end - n:end]) if end >= n else None

    rets = [b / a - 1 for a, b in zip(px[-22:-1], px[-21:])]
    usual = statistics.stdev(rets[:-1]) if len(rets) >= 21 else None
    s50, prev50 = sma(50), sma(50, 1)
    crossed = None
    if s50 and prev50 and len(px) > 50 and (px[-1] > s50) != (px[-2] > prev50):
        crossed = "above" if px[-1] > s50 else "below"
    return {"date": closes[-1][0], "close": px[-1], "d1": chg(1), "d5": chg(5), "d20": chg(20),
            "sma50": s50, "sma200": sma(200), "usual": usual, "crossed": crossed, "n": len(px)}


def flow_stats(row: dict | None) -> dict | None:
    """One session's rollup row. Call share is of premium beyond intrinsic value."""
    if not row:
        return None
    c, p = to_float(row.get("ExtCallPremium")), to_float(row.get("ExtPutPremium"))
    share = c / (c + p) if c is not None and p is not None and c + p > 0 else None
    return {"call_share": share, "lean": lean(share), "trades": to_float(row.get("Trades")),
            "premium": to_float(row.get("TotalPremium")),
            "financing": to_float(row.get("FinancingShare")),
            "iv_pct": to_float(row.get("IVPct")), "earn": to_float(row.get("DaysToEarn")),
            "biggest": row.get("BiggestTrade") or ""}


def lean(share: float | None) -> str | None:
    if share is None:
        return None
    return "call-heavy" if share >= CALL_HEAVY else "put-heavy" if share <= PUT_HEAVY else "balanced"


def iv_word(pct: float | None) -> str | None:
    if pct is None:
        return None
    return "cheap" if pct <= IV_CHEAP else "expensive" if pct >= IV_RICH else "normal"


def sessions_after(cal: list[str], start: str, end: str) -> int:
    return sum(1 for d in cal if start < d <= end)


def latest_note(rows: list[dict], sym: str) -> dict | None:
    """The newest analysis row for a name; the later run wins on one date."""
    want = ALIASES.get(sym, (sym,))
    hits = [r for r in rows if str(r.get("ticker", "")).upper() in want]
    return max(hits, key=lambda r: (str(r["date"]), stamp(r.get("created_datetime"))), default=None)


def stamp(x) -> str:
    """Sheets drops the hour's leading zero, so `9:30` would sort after `10:30`."""
    day, _sep, clock = str(x or "").partition(" ")
    return f"{day} {clock.zfill(8)}"


def split_regime(text: str) -> tuple[str, str]:
    """`BEAR + E-VOL — why` as its label and its reason."""
    head, _sep, body = str(text or "").partition("—")
    return head.strip(), body.strip()


PLAIN = {"BULL": "rising", "BEAR": "falling", "RANGE": "sideways", "L-VOL": "calm",
         "H-VOL": "high volatility", "E-VOL": "volatility expanding", "RISK-ON": "risk appetite",
         "RISK-OFF": "risk aversion"}


def plain(head: str) -> str:
    """The label's codes in words, or nothing when any part is not a known code."""
    words = [PLAIN.get(x.strip()) for x in head.split("+")]
    return ", ".join(words) if all(words) else ""


def correlation(a: list[tuple[str, float]], b: list[tuple[str, float]], n: int = 60) -> float | None:
    da, db = dict(a), dict(b)
    days = sorted(set(da) & set(db))[-n - 1:]
    if len(days) < n + 1:
        return None
    ra = [da[y] / da[x] - 1 for x, y in zip(days, days[1:])]
    rb = [db[y] / db[x] - 1 for x, y in zip(days, days[1:])]
    return statistics.correlation(ra, rb)


def changes(name: str, price: dict | None, now: dict | None, before: dict | None,
            iv_ok: bool) -> list[str]:
    """What is different since the session before, in plain sentences."""
    out = []
    if price:
        if price["crossed"]:
            out.append(f"{name} closed {price['crossed']} its 50-day average.")
        if price["usual"] and price["d1"] is not None and abs(price["d1"]) >= BIG_MOVE * price["usual"]:
            out.append(f"{name} moved {price['d1']:+.1%}, more than twice its usual day.")
    if now and before:
        if now["lean"] and before["lean"] and now["lean"] != before["lean"]:
            out.append(f"{name} flow went from {before['lean']} to {now['lean']}.")
        a, b = iv_word(before["iv_pct"]), iv_word(now["iv_pct"])
        if iv_ok and a and b and a != b:
            out.append(f"{name} options went from {a} to {b}.")
    return out


def upcoming(events: list[dict], today: str, days: int = MACRO_DAYS) -> list[dict]:
    end = (date.fromisoformat(today) + timedelta(days=days)).isoformat()
    return sorted((x for x in events if today <= x["date"] <= end), key=lambda x: x["date"])


def calendar_gaps(verified: dict, today: str, days: int = MACRO_DAYS) -> list[str]:
    """Event types whose official schedule ends before the window does."""
    end = (date.fromisoformat(today) + timedelta(days=days)).isoformat()
    return sorted(k for k, v in verified.items() if k != "fomc_minutes" and str(v) < end)


def assemble(closes: dict, rollups: dict[str, dict[str, dict]], analysis: list[dict],
             events: list[dict], verified: dict, watch: dict | None, today: str) -> dict:
    """Everything the page prints. `rollups` maps a session to its rows by symbol."""
    sessions = sorted(rollups)
    flow_date = sessions[-1] if sessions else None
    cal = sorted({d for s in closes.values() for d, _c in s} | set(sessions))
    last = cal[-1] if cal else today
    names, moved = [], []
    for sym, name in FOCUS:
        series = closes.get(sym, [])
        price = price_stats(series)
        hist = [(d, flow_stats(rollups[d].get(sym))) for d in sessions]
        now = hist[-1][1] if hist else None
        before = hist[-2][1] if len(hist) > 1 else None
        iv_ok = len(series) >= IV_MIN_SESSIONS
        note = latest_note(analysis, sym)
        names.append({"sym": sym, "name": name, "price": price, "flow": now, "hist": hist,
                      "iv_ok": iv_ok, "note": note,
                      "note_age": sessions_after(cal, str(note["date"]), last) if note else None})
        moved += changes(sym, price, now, before, iv_ok)
    market = latest_note(analysis, "MARKET")
    pairs = [correlation(closes.get(a, []), closes.get(b, []))
             for a, b in (("NVDA", "SMH"), ("NVDA", "TSM"), ("SMH", "TSM"))]
    return {"today": today, "last": last, "price_date": max((s[-1][0] for s in closes.values() if s), default=None),
            "owed": [s for s in sessions if market and s > str(market["date"])],
            "flow_date": flow_date, "names": names, "moved": moved,
            "indexes": [{"sym": s, "name": n, "price": price_stats(closes.get(s, []))}
                        for s, n in MARKET],
            "market": market, "watch": watch,
            "market_age": sessions_after(cal, str(market["date"]), last) if market else None,
            "chips": statistics.fmean(pairs) if None not in pairs else None,
            "events": upcoming(events, today), "gaps": calendar_gaps(verified, today)}


# ── render ────────────────────────────────────────────────────────────────────

CSS = """
.b-sub{color:var(--ink-2);max-width:72ch;margin:0 0 10px}
.b-tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px;margin:14px 0}
.b-box{background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:16px 18px}
.b-box h3{margin:0;font-size:18px}.b-box h3 span{font-weight:400;font-size:14px;color:var(--ink-2);margin-left:6px}
.b-big{font-size:22px;font-weight:600;margin:4px 0}
.b-small{font-size:13px;color:var(--ink-2)}
.b-warn{border-left:3px solid var(--warning);background:var(--warning-wash);padding:10px 14px;
  margin:12px 0;border-radius:4px}
.b-scroll{overflow-x:auto}
.b-table{border-collapse:collapse;width:100%;font-size:14px;background:var(--panel)}
.b-table th,.b-table td{padding:9px 10px;text-align:left;border-bottom:1px solid var(--rule);white-space:nowrap}
.b-table th{font-size:12px;color:var(--ink-2);font-weight:500}
.b-table .n{text-align:right;font-variant-numeric:tabular-nums}
.b-up{color:var(--good)}.b-down{color:var(--critical)}
.b-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:16px;margin-top:14px}
.b-box ul{margin:10px 0;padding-left:18px}.b-box li{margin:6px 0;line-height:1.45}
.b-note{border-top:1px solid var(--rule);margin-top:12px;padding-top:12px;font-size:14px;line-height:1.5}
.b-box details{margin-top:8px;font-size:13px;color:var(--ink-2)}.b-box summary{cursor:pointer}
section>h2{margin-top:34px}
.b-scroll+.b-sub{margin-top:12px}
.b-table a{color:var(--s1);text-decoration:none}
"""


def e(x) -> str:
    return html.escape(str(x), quote=True)


def pct(x: float | None, digits: int = 1) -> str:
    if x is None:
        return DASH
    cls = "b-up" if x > 0 else "b-down" if x < 0 else ""
    return f'<span class="{cls}">{x * 100:+.{digits}f}%</span>'


def plain_pct(x: float | None) -> str:
    """No colour: a falling VIX is not bad news."""
    return DASH if x is None else f"{x * 100:+.1f}%"


def versus(close: float, avg: float | None, n: int) -> str:
    if avg is None:
        return f"no {n}-day average yet"
    side = "above" if close > avg else "below"
    return f"{abs(close / avg - 1):.1%} {side} its {n}-day average ({avg:,.2f})"


def sessions_word(n: int) -> str:
    return "today's session" if n == 0 else "1 session old" if n == 1 else f"{n} sessions old"


def bullets(x: dict) -> list[str]:
    """The computed lines of one card."""
    p, f, out = x["price"], x["flow"], []
    if p:
        out.append(f"<b>Trend:</b> {versus(p['close'], p['sma50'], 50)}; "
                   f"{versus(p['close'], p['sma200'], 200)}.")
        if p["usual"]:
            out.append(f"<b>Usual day:</b> about ±{p['usual']:.1%}. Last session: {pct(p['d1'])}.")
    if f:
        if f["call_share"] is None:
            out.append("<b>Flow:</b> no premium to split between calls and puts.")
        else:
            past = [h["call_share"] for _d, h in x["hist"][:-1] if h and h["call_share"] is not None]
            was = f" Average of the {len(past)} sessions before: {statistics.fmean(past):.0%}." if past else ""
            out.append(f"<b>Flow:</b> {f['lean']}. Calls were {f['call_share']:.0%} of time-value "
                       f"premium, from {f['trades'] or 0:.0f} large trades.{was}")
        if f["financing"] is not None and f["financing"] >= FINANCING:
            out.append(f"<b>Careful:</b> {f['financing']:.0%} of all premium was deep in the money. "
                       "That is usually financing, not a view.")
        if f["iv_pct"] is not None and x["iv_ok"]:
            out.append(f"<b>Option cost:</b> {iv_word(f['iv_pct'])}. Volatility is higher than on "
                       f"{f['iv_pct']:.0%} of days in the past year.")
        elif f["iv_pct"] is not None:
            out.append("<b>Option cost:</b> too little history to call it cheap or expensive.")
        if f["earn"] is not None and f["earn"] >= 0:
            near = " A 65-day trade opened now would hold through it." if f["earn"] <= EARNINGS_NEAR else ""
            out.append(f"<b>Earnings:</b> in {f['earn']:.0f} days.{near}")
    else:
        out.append("<b>Flow:</b> no large trades in this session's feed.")
    return out


def note_html(x: dict) -> str:
    n = x["note"]
    if not n:
        return '<div class="b-note b-small">The written analysis has not covered this name.</div>'
    head, body = split_regime(n.get("regime"))
    age = x["note_age"]
    old = ", so it may be out of date" if age > NOTE_FRESH else ""
    lv = "".join(f"<li><b>{lab}:</b> {e(n[k])}</li>" for lab, k in
                 (("Would confirm it", "trigger"), ("Would break it", "invalidation")) if n.get(k))
    sig = "".join(f"<li>{e(s)}</li>" for s in str(n.get("signal", "")).splitlines() if s.strip())
    play = str(n.get("play") or "").strip()
    idea = f"<p>Idea it wrote that day (not a tested edge): {e(play)}</p>" if play else ""
    return (f'<div class="b-note"><b>Last written note, {e(n["date"])}</b> '
            f'<span class="b-small">({sessions_word(age)}{old})</span>'
            f"<p>{e(head)}{': ' + e(body) if body else ''}</p>"
            f"<ul>{lv}</ul>"
            f"<details><summary>Evidence and idea</summary><ul>{sig}</ul>{idea}</details></div>")


def table(d: dict) -> str:
    rows = []
    for x in d["names"]:
        p, f = x["price"], x["flow"]
        side = DASH if not p or not p["sma50"] else "above" if p["close"] > p["sma50"] else "below"
        iv = iv_word(f["iv_pct"]) if f and x["iv_ok"] else None
        earn = f"{f['earn']:.0f} days" if f and f["earn"] is not None and f["earn"] >= 0 else DASH
        close = f"{p['close']:,.2f}" if p else DASH
        rows.append(
            f'<tr><td><a href="#{x["sym"]}"><b>{x["sym"]}</b></a></td>'
            f'<td class="n">{close}</td>'
            + "".join(f'<td class="n">{pct(p[k]) if p else DASH}</td>' for k in ("d1", "d5", "d20"))
            + f"<td>{side}</td><td>{(f and f['lean']) or DASH}</td><td>{iv or DASH}</td><td>{earn}</td></tr>")
    return ('<div class="b-scroll"><table class="b-table"><thead><tr><th>Name</th><th class="n">Close</th>'
            '<th class="n">1 day</th><th class="n">5 days</th><th class="n">20 days</th>'
            "<th>50-day average</th><th>Flow</th><th>Option cost</th><th>Earnings</th></tr></thead><tbody>"
            + "".join(rows) + "</tbody></table></div>")


def warnings(d: dict) -> list[str]:
    out = []
    if d["flow_date"] is None:
        out.append("No flow file could be read, so the flow lines are missing.")
    else:
        ends = {x["price"]["date"] for x in d["names"] if x["price"]}
        if ends and max(ends) != d["flow_date"]:
            out.append(f"Prices end {max(ends)} and flow ends {d['flow_date']}. "
                       "The two lines describe different sessions.")
    if d["market"] is None:
        out.append("The written analysis could not be read.")
    elif d["market_age"]:
        n = d["market_age"]
        runs = ", ".join(f"<code>python3 -m scripts.analysis_pipeline --date {x}</code>" for x in d["owed"])
        out.append(f"The written market read is {n} session{'s' if n > 1 else ''} behind."
                   + (f" To catch up, run: {runs}." if runs else ""))
    lost = [x["sym"] for x in d["names"] if not x["price"]]
    if lost:
        out.append(f"No price for {', '.join(lost)}.")
    return out


def fragment(d: dict) -> str:
    css = (ASSETS / "page.css").read_text(encoding="utf-8") + CSS
    tiles = ""
    for i in d["indexes"]:
        p = i["price"]
        if p:
            move = plain_pct if i["sym"] == "^VIX" else pct
            line = versus(p["close"], p["sma50"], 50) if i["sym"] != "^VIX" else f"5 sessions: {plain_pct(p['d5'])}"
            tiles += (f'<div class="b-box"><div class="b-small">{e(i["name"])}</div>'
                      f'<div class="b-big">{p["close"]:,.2f}</div>'
                      f'<div class="b-small">{move(p["d1"])} on {p["date"]}<br>{line}</div></div>')
    w = d["watch"]
    if w:
        tiles += (f'<div class="b-box"><div class="b-small">Regime watch</div><div class="b-big">{e(w["status"])}</div>'
                  f'<div class="b-small">{e(w["n_confirm"])} of 4 stress checks met on {e(w["date"])}. '
                  "It describes; it does not predict.</div></div>")
    read = ""
    if d["market"]:
        head, body = split_regime(d["market"]["regime"])
        said = f" ({plain(head)})" if plain(head) else ""
        sig = "".join(f"<li>{e(s.strip())}</li>" for s in str(d["market"].get("signal", "")).splitlines()
                      if s.strip())
        read = (f'<div class="b-box"><b>Written market read, {e(d["market"]["date"])}: {e(head)}{said}</b>'
                f"<p>{e(body[:1].upper() + body[1:])}</p>"
                f"<details><summary>Evidence</summary><ul>{sig}</ul></details></div>")
    warn = "".join(f'<div class="b-warn">{x}</div>' for x in warnings(d))
    moved = ("<ul>" + "".join(f"<li>{e(m)}</li>" for m in d["moved"]) + "</ul>" if d["moved"]
             else '<p class="b-sub">Nothing crossed a line the page watches.</p>')
    chips = (f'<p class="b-sub">NVDA, SMH and TSM have moved together lately (average correlation '
             f'{d["chips"]:.2f} over 60 sessions). Holding all three is close to one bet.</p>'
             if d["chips"] is not None and d["chips"] >= 0.6 else "")
    ev = "".join(f"<li>{e(x['date'])}: {e(str(x['type']).upper().replace('_', ' '))}, {e(x['label'])}</li>"
                 for x in d["events"]) or "<li>None in the calendar file.</li>"
    gap = (f'<p class="b-small">The calendar file has no published dates that far ahead for: '
           f'{e(", ".join(g.upper() for g in d["gaps"]))}.</p>' if d["gaps"] else "")
    cards = "".join(
        f'<article class="b-box" id="{x["sym"]}"><h3>{x["sym"]}<span>{e(x["name"])}</span></h3>'
        + (f'<div class="b-big">{x["price"]["close"]:,.2f}</div>' if x["price"] else "")
        + "<ul>" + "".join(f"<li>{b}</li>" for b in bullets(x)) + "</ul>"
        + (f'<p class="b-small">Largest trade: {e(x["flow"]["biggest"])}.</p>'
           if x["flow"] and x["flow"]["biggest"] else "")
        + ('<p class="b-small">ANT is Anthropic, which makes the model that writes these notes.</p>'
           if x["sym"] == "ANT" else "")
        + note_html(x) + "</article>" for x in d["names"])
    return f"""<title>Focus briefing</title><style>{css}</style>
<main class="wrap">
  <header class="masthead"><h1>Focus briefing</h1>
    <p class="b-sub">Prices to {e(d['price_date'] or 'none')}, options flow to {e(d['flow_date'] or 'none')}.
      This is context, not a signal: no rule on this page has been shown to beat holding the shares.</p></header>
  {warn}
  <section><h2>The market</h2><div class="b-tiles">{tiles}</div>{read}</section>
  <section><h2>Your names</h2>{table(d)}{chips}</section>
  <section><h2>What changed in the last session</h2>{moved}</section>
  <section><h2>Scheduled in the next {MACRO_DAYS} days</h2><ul>{ev}</ul>{gap}</section>
  <section><h2>Name by name</h2>
    <p class="b-sub">Flow counts Barchart's large trades only. It rarely shows who bought,
      so call-heavy is not the same as bullish.</p>
    <div class="b-cards">{cards}</div></section>
</main>"""


# ── loading ───────────────────────────────────────────────────────────────────

def load_closes() -> dict[str, list[tuple[str, float]]]:
    import yfinance as yf

    from lib.regime_watch import drop_partial
    syms = [s for s, _n in FOCUS + MARKET]
    df = yf.download(syms, period="2y", auto_adjust=False, progress=False)["Close"]
    out = {}
    for s in syms:
        one = drop_partial(df[[s]].rename(columns={s: "Close"}))
        out[s] = [(i.strftime("%Y-%m-%d"), float(c)) for i, c in one["Close"].items()
                  if math.isfinite(c)]
    return out


def parse_rollup(text: str) -> dict[str, dict]:
    keep = {s for s, _n in FOCUS}
    return {r["Symbol"]: r for r in csv.DictReader(io.StringIO(text)) if r.get("Symbol") in keep}


def load_rollups(refresh: bool = False, n: int = FLOW_SESSIONS, folders=None, fetch=None,
                 cache: Path = CACHE) -> dict[str, dict[str, dict]]:
    """The newest `n` sessions. The newest is always read again: enrichment may still
    be running on it. Earlier ones come from the cache."""
    from lib.drive_client import get_drive_client, trading_day
    from scripts.analysis_pipeline.fetch import fetch_scored_csv
    folders = folders or (lambda: get_drive_client().list_date_folders())
    fetch = fetch or fetch_scored_csv
    et = datetime.now(ZoneInfo("America/New_York"))
    done = trading_day() if (et.hour, et.minute) >= (16, 15) else (et.date() - timedelta(days=1)).isoformat()
    days = [d for d in sorted(folders()) if d <= done][-n:]

    def one(d):
        path = cache / f"rollup-{d}.csv"
        if d != days[-1] and path.exists() and not refresh:
            return path.read_text(encoding="utf-8")
        text = fetch(d)
        if d != days[-1] and parse_rollup(text):
            cache.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return text

    with ThreadPoolExecutor(max_workers=3) as ex:
        got = dict(zip(days, map(parse_rollup, ex.map(one, days))))
    return {d: r for d, r in got.items() if r}


def flow_closes(rows: list[dict]) -> dict[str, float]:
    """The session's close per name, from the enriched flow rows' `price_d`."""
    out = {}
    for r in rows:
        c = to_float(r.get("price_d"))
        if c and c > 0:
            out.setdefault(str(r.get("Symbol", "")).upper(), c)
    return out


def fill_last(closes: dict, day: str, extra: dict[str, float]) -> tuple[dict, list[str]]:
    """Yahoo can publish a close a day late. Append the flow file's close for `day`
    where Yahoo has none; never replace a close it does have."""
    out, filled = dict(closes), []
    for sym, series in closes.items():
        if series and series[-1][0] < day and sym in extra:
            out[sym] = series + [(day, extra[sym])]
            filled.append(sym)
    return out, filled


def load_watch(path: Path = WATCH_CSV) -> dict | None:
    try:
        rows = list(csv.DictReader(path.open(encoding="utf-8")))
    except OSError:
        return None
    return max(rows, key=lambda r: r["date"], default=None)


def load_events(path: Path = MACRO_YML) -> tuple[list[dict], dict]:
    import yaml
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    return ([{**x, "date": str(x["date"])} for x in doc["events"]],
            {k: str(v) for k, v in doc["meta"]["verified_through"].items()})


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--refresh", action="store_true", help="re-read earlier sessions from Drive")
    ap.add_argument("--out", default=str(ROOT / "site" / PAGE_NAME))
    args = ap.parse_args(argv)
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
    from lib import sheets_client
    from lib.logger import setup_logging
    from scripts import dashboard
    setup_logging()

    def soft(label, fn, default):
        """One failed source leaves a warning on the page, not a missing page."""
        try:
            return fn()
        except Exception as ex:  # noqa: BLE001
            print(f"  {label}: not read ({type(ex).__name__}: {ex})", file=sys.stderr)
            return default

    with ThreadPoolExecutor(max_workers=3) as ex:
        px = ex.submit(soft, "prices", load_closes, {})
        fl = ex.submit(soft, "flow", lambda: load_rollups(args.refresh), {})
        an = ex.submit(soft, "analysis", lambda: sheets_client.get_all_rows("AnalysisClaude"), [])
        closes, rollups, analysis = px.result(), fl.result(), an.result()
    if not closes and not rollups:
        print("Neither prices nor flow could be read. The old page is kept.", file=sys.stderr)
        return 1
    day = max(rollups, default=None)
    if day and any(s and s[-1][0] < day for s in closes.values()):
        from scripts.analysis_pipeline.fetch import load_flow_rows_for_scoring
        extra = soft("flow closes", lambda: flow_closes(load_flow_rows_for_scoring(day)), {})
        closes, filled = fill_last(closes, day, extra)
        print(f"  closes for {day} from the flow file: {', '.join(filled) or 'none'}")
    events, verified = load_events()
    d = assemble(closes, rollups, analysis, events, verified, load_watch(), date.today().isoformat())
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(dashboard.document(fragment(d), "briefing",
                                      dashboard.site_pages(out.parent) | {PAGE_NAME}), encoding="utf-8")
    print(f"briefing -> {out}  prices to {d['price_date']}, flow to {d['flow_date']}, "
          f"market read {d['market']['date'] if d['market'] else 'none'}")
    for w in warnings(d):
        print("  ! " + w.replace("<code>", "").replace("</code>", ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
