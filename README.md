# Vendor Enquiry Filter, demo

A done for you automation demo for vendors who run ads and drown in enquiries.
The filter answers every enquiry instantly, asks the few questions that
separate a buyer from a browser, pushes real buyers to the owner with a
short summary, and politely parks time wasters with the price list.
Nobody waits, nobody gets lost.

Demo vendor, demo catalogue, demo prices. No real WhatsApp connection.

## Files

- `workflow.json`, the n8n workflow. Import it into n8n.
- `classifier.js`, the rules engine source. The workflow embeds a copy.
- `index.html`, the demo inbox page. Vendor switcher, live enquiry stream,
  owner inbox, parked list, daily digest view.
- `serve.py`, serves the page and proxies `/n8n/` to n8n on port 5678.
- `tests/test-enquiries.json`, 14 sample enquiries across 4 vendor types.
- `tests/run_tests.py`, posts them to the live webhook and writes results.
- `test-results.md`, results of the last test run.

## How to run

1. Install n8n, version 2.50.7 or newer: `npm install n8n`
2. Start n8n with user management off for this local demo, and with the
   workflow publication service off. n8n 2.50.7 defaults to a publication
   service path that does not register webhooks for workflows imported
   from the command line, so the classic activation path is needed:
   `N8N_USER_MANAGEMENT_DISABLED=true N8N_USE_WORKFLOW_PUBLICATION_SERVICE=false N8N_PORT=5678 n8n start`
   The workflow file already carries a webhookId on each webhook node.
   Without one, n8n prefixes the webhook path with the workflow id and
   node name and the public URL breaks. Do not remove them.
3. Import the workflow: `n8n import:workflow --input workflow.json`
   then activate it: `n8n update:workflow --id <id> --active=true`
   (find the id with `n8n export:workflow --all`, or in the editor).
4. Serve the demo page: `python3 serve.py 8477`
   then open http://localhost:8477/
5. Test it: `python3 tests/run_tests.py`
   Verified 7 Dec 2026 against the live n8n webhook: 14 of 14 samples
   passed, 6 real buyers and 8 time wasters routed correctly, digest
   counts matched. Full results in `test-results.md`.

## How the filter scores

Score 4 or more means real buyer, below 4 means time waster.
Ready to pay or deposit is 3 points. A budget or amount is 1 to 2 points.
Urgent timing is 2 points. A delivery location is 1 point.
A specific product named is 2 points. Only asking how much is minus 2.
Haggling is minus 2. Stalling is minus 1. A greeting alone is minus 2.

## AI slot

The classifier is rules based and needs no key. When a Gemini key is
available, add an AI Classifier node (Gemini) between Classify Enquiry
and Log Enquiry in the workflow. Keep the output shape the same:
score, verdict, reasons, ownerAlert, autoReply. A sticky note in the
workflow marks the spot.

## What is still missing for a real client

- A WhatsApp Business Platform number, Meta business verification, and
  approved message templates. Micro businesses without CAC documents
  cannot pass verification, so check this first.
- A Gemini key, only if the AI classifier is wanted. The rules version
  works without it.
- A Paystack key, for payment links and virtual accounts per order.
- A server of their own, about 10 to 15 dollars a month, with n8n
  installed and the workflow imported.
- The client's own catalogue, prices, delivery areas and bank details,
  wired into the workflow and the page.
