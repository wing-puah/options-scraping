#!/usr/bin/env bash
# Sleep to each target UTC time in $TIMES, running a flow scrape at each; then,
# if $UNUSUAL_TIME is set, sleep to it and run the unusual scrape.
#
# Times are UTC HHMM, space-separated (e.g. "1730 1830 1930"). A target already
# in the past fires immediately rather than being skipped — compile_flow.py
# dedupes snapshots, so an extra capture is harmless but a missing one is not.
#
# Deliberately NOT `set -e` on the scrape itself: one failed capture must not
# cost every later one. Failures surface as ::warning:: annotations.
#
# A refused Barchart login (exit $AUTH_EXIT) is retried after $AUTH_RETRY_DELAY
# seconds, up to $AUTH_RETRIES more times. Barchart silently refuses about half
# of fresh logins from GitHub runners; the same runner often gets in a few
# minutes later (2026-12-16 tally of 28 runs). Without this, a refusal cost the
# whole hourly slot. Any other failure is not retried.
set -uo pipefail

: "${TIMES:=}"
: "${UNUSUAL_TIME:=}"
: "${AUTH_RETRIES:=2}"
: "${AUTH_RETRY_DELAY:=180}"
# Overridable for tests only.
: "${SCRAPE_CMD:=python scripts/collector/daily/scrape_flow.py}"

# Must equal lib.barchart.session.BARCHART_AUTH_EXIT_CODE (pinned by a test).
AUTH_EXIT=5

now_hhmm() { date -u +%H%M; }

# Poll rather than compute a delta: no date-arithmetic or DST edge cases, and the
# 30s granularity is irrelevant against hourly targets.
sleep_until() {
  local target="$1"
  while [ "$((10#$(now_hhmm)))" -lt "$((10#$target))" ]; do
    sleep 30
  done
}

scrape() {
  local mode="$1" label="$2" try=0 rc
  while :; do
    echo "--- $(date -u +%H:%M) UTC — scraping --mode $mode ---"
    $SCRAPE_CMD --mode "$mode"
    rc=$?
    if [ "$rc" -eq 0 ]; then
      echo "--- $(date -u +%H:%M) UTC — $mode scrape OK ---"
      return 0
    fi
    if [ "$rc" -eq "$AUTH_EXIT" ] && [ "$try" -lt "$AUTH_RETRIES" ]; then
      try=$((try + 1))
      echo "::warning::$mode scrape for $label UTC: Barchart refused the login; retry $try/$AUTH_RETRIES in ${AUTH_RETRY_DELAY}s"
      sleep "$AUTH_RETRY_DELAY"
      continue
    fi
    echo "::warning::$mode scrape for $label UTC failed (exit $rc); continuing"
    return 0
  done
}

for t in $TIMES; do
  echo "=== waiting for $t UTC (now $(date -u +%H:%M)) ==="
  sleep_until "$t"
  scrape flow "$t"
done

if [ -n "$UNUSUAL_TIME" ]; then
  echo "=== waiting for $UNUSUAL_TIME UTC (now $(date -u +%H:%M)) ==="
  sleep_until "$UNUSUAL_TIME"
  scrape unusual "$UNUSUAL_TIME"
fi

echo "=== pacemaker leg done at $(date -u +%H:%M) UTC ==="
