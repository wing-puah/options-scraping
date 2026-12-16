"""The pacing loop retries a refused Barchart login, and nothing else.

Runs the real `.github/scripts/pace_scrapes.sh` against a stub scraper that
exits with a scripted sequence of codes. A target time of 0000 has always
passed, so each slot fires at once.
"""
import os
import re
import subprocess
from pathlib import Path

from lib.barchart.session import BARCHART_AUTH_EXIT_CODE

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github" / "scripts" / "pace_scrapes.sh"


def _run(tmp_path, codes, retries=2, times="0000", unusual=""):
    """Run the pacer with a stub whose Nth call exits codes[N]; return (calls, stdout)."""
    seq = tmp_path / "codes"
    seq.write_text("\n".join(str(c) for c in codes) + "\n")
    log = tmp_path / "calls"
    stub = tmp_path / "stub.sh"
    stub.write_text(
        "#!/usr/bin/env bash\n"
        f'echo "$*" >> "{log}"\n'
        f'code=$(head -n1 "{seq}"); sed -i.bak 1d "{seq}"\n'
        'exit "${code:-0}"\n'
    )
    stub.chmod(0o755)
    env = {**os.environ, "TIMES": times, "UNUSUAL_TIME": unusual,
           "AUTH_RETRIES": str(retries), "AUTH_RETRY_DELAY": "0",
           "SCRAPE_CMD": str(stub)}
    out = subprocess.run(["bash", str(SCRIPT)], env=env, cwd=ROOT,
                         capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, out.stderr
    calls = log.read_text().splitlines() if log.exists() else []
    return calls, out.stdout


def test_auth_exit_matches_the_library_constant():
    text = SCRIPT.read_text()
    assert re.search(rf"^AUTH_EXIT={BARCHART_AUTH_EXIT_CODE}$", text, re.M)


def test_refused_login_is_retried_until_it_succeeds(tmp_path):
    a = BARCHART_AUTH_EXIT_CODE
    calls, out = _run(tmp_path, [a, a, 0])
    assert calls == ["--mode flow"] * 3
    assert "flow scrape OK" in out
    assert out.count("Barchart refused the login") == 2


def test_retries_stop_at_the_cap(tmp_path):
    a = BARCHART_AUTH_EXIT_CODE
    calls, out = _run(tmp_path, [a, a, a, 0], retries=2)
    assert len(calls) == 3
    assert f"failed (exit {a})" in out
    assert "scrape OK" not in out


def test_other_failures_are_not_retried(tmp_path):
    calls, out = _run(tmp_path, [1, 0])
    assert calls == ["--mode flow"]
    assert "failed (exit 1)" in out


def test_a_failed_slot_does_not_cost_later_slots(tmp_path):
    a = BARCHART_AUTH_EXIT_CODE
    calls, out = _run(tmp_path, [a, 0], retries=0, times="0000 0000",
                      unusual="0000")
    assert calls == ["--mode flow", "--mode flow", "--mode unusual"]
    assert "pacemaker leg done" in out
