#!/usr/bin/env python3
"""End to end test for the vendor enquiry filter.

Posts every enquiry in tests/test-enquiries.json to the live n8n webhook
and checks the verdict against the expected one. Writes test-results.md
next to this script. Usage, with n8n running:

  python3 tests/run_tests.py
"""
import json
import os
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEBHOOK = os.environ.get("ENQUIRY_WEBHOOK", "http://127.0.0.1:5678/webhook/enquiry")
DIGEST = os.environ.get("DIGEST_WEBHOOK", "http://127.0.0.1:5678/webhook/digest")

with open(os.path.join(BASE, "tests", "test-enquiries.json")) as f:
    cases = json.load(f)

rows = []
passed = 0
for case in cases:
    payload = json.dumps({k: case[k] for k in ("message", "sender", "channel", "vendor")}).encode()
    req = urllib.request.Request(WEBHOOK, data=payload, method="POST",
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            result = json.load(resp)
    except Exception as e:
        result = {"verdict": "ERROR: " + str(e), "score": "-", "reasons": []}
    ok = result.get("verdict") == case["expected"]
    passed += ok
    rows.append((case, result, ok))

try:
    with urllib.request.urlopen(DIGEST, timeout=20) as resp:
        digest = json.load(resp)
except Exception as e:
    digest = {"error": str(e)}

lines = []
lines.append("# Enquiry filter, end to end test results")
lines.append("")
lines.append("Posted %d sample enquiries to the live n8n webhook. %d passed, %d failed."
             % (len(cases), passed, len(cases) - passed))
lines.append("")
lines.append("| # | Vendor | Message | Score | Verdict | Expected | Result |")
lines.append("|---|--------|---------|-------|---------|----------|--------|")
for case, result, ok in rows:
    msg = case["message"].replace("|", "/")
    lines.append("| %d | %s | %s | %s | %s | %s | %s |"
                 % (case["id"], case["vendor"], msg, result.get("score"),
                    result.get("verdict"), case["expected"], "PASS" if ok else "FAIL"))
lines.append("")
lines.append("## Reasons given by the filter")
lines.append("")
for case, result, ok in rows:
    reasons = ", ".join(result.get("reasons") or [])
    lines.append("- #%d (%s): %s" % (case["id"], result.get("verdict"), reasons))
lines.append("")
lines.append("## Daily digest after the run")
lines.append("")
lines.append("```")
lines.append(digest.get("digest", str(digest)))
lines.append("```")
lines.append("")
lines.append("Digest counts: total %s, buyers %s, parked %s."
             % (digest.get("total"), digest.get("buyers"), digest.get("parked")))

out = os.path.join(BASE, "test-results.md")
with open(out, "w") as f:
    f.write("\n".join(lines) + "\n")

print("%d/%d passed, results in %s" % (passed, len(cases), out))
for case, result, ok in rows:
    print(("PASS" if ok else "FAIL"), "#%d" % case["id"], result.get("verdict"), "score", result.get("score"))
