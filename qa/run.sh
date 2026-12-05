#!/usr/bin/env bash
# Proves the gate can fail: the example must pass, and each broken copy must fail on its own rule.
set -u
cd "$(dirname "$0")/.."
SK=plugins/ai-ux-simplifier/skills/ai-ux-simplifier
CHECK="python3 $SK/scripts/check.py"
GOOD=$SK/assets/example.html
TMP=qa/.tmp; rm -rf "$TMP"; mkdir -p "$TMP"
fail=0

$CHECK "$GOOD" >/dev/null; rc=$?
if [ $rc -eq 0 ]; then echo "ok    example passes"; else echo "FAIL  example should pass (exit $rc)"; fail=1; fi

$CHECK $SK/assets/template.html > "$TMP/template.out"; rc=$?
if [ $rc -eq 1 ] && grep -q "no template placeholder left" "$TMP/template.out"; then echo "ok    raw template fails on placeholders"; else echo "FAIL  raw template should fail on placeholders"; fail=1; fi

bad() { # name, sed expression, text the FAIL line must contain
  sed "$2" "$GOOD" > "$TMP/$1.html"
  if cmp -s "$GOOD" "$TMP/$1.html"; then echo "FAIL  $1: the fixture changed nothing"; fail=1; return; fi
  $CHECK "$TMP/$1.html" > "$TMP/$1.out"; rc=$?
  if [ $rc -eq 1 ] && grep "^FAIL" "$TMP/$1.out" | grep -q "$3"; then echo "ok    $1 fails: $3"
  else echo "FAIL  $1 should fail on: $3 (exit $rc)"; fail=1; fi
}
bad two-buttons   's|<p class="under">|<button class="cta">Other</button><p class="under">|' "exactly one primary button"
bad too-wordy     's|<p class="why">Same product, new opening line.</p>|<p class="why">This ad was assembled from the original and keeps the same ad set, the same link and the same button that were configured before, with a new opening line written to test another hook.</p>|' "at most 25 words"
bad six-clicks    's|data-goal="3"|data-goal="6"|' "click goal of at most 3"
bad detail-open   's|data-detail hidden|data-detail|' "technical detail"
bad green-unearned 's| data-verified="[^"]*"||' "green names what the system checked"
bad dead-end      's|<div class="two"><button class="btn" id="retry">.*</div>||' "error offers a way out"
bad status-only   's| data-thing||' "shows the thing itself"
bad form-field    's|<p class="why">|<input name="a"><p class="why">|' "no form fields in view"
bad advanced-open 's|id="adv" hidden|id="adv"|' "starts hidden"
bad two-happy     's|data-screen="done" data-path="auto"|data-screen="done" data-path="happy"|' "one screen on the happy path"

rm -rf "$TMP"
[ $fail -eq 0 ] && echo "all gate tests passed" || echo "gate tests FAILED"
exit $fail
