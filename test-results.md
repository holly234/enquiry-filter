# Enquiry filter, end to end test results

Posted 14 sample enquiries to the live n8n webhook. 14 passed, 0 failed.

| # | Vendor | Message | Score | Verdict | Expected | Result |
|---|--------|---------|-------|---------|----------|--------|
| 1 | hair | Hi, how much is the 26 inch bone straight with frontal? I need it for Saturday, I am in Lekki, I can pay now | 8 | buyer | buyer | PASS |
| 2 | hair | How much | -2 | time waster | time waster | PASS |
| 3 | hair | Last price for the wig? My friend sells it cheaper | 0 | time waster | time waster | PASS |
| 4 | hair | I want the 22 inch DD bone straight, send your account, I will pay now, deliver to Ikeja | 6 | buyer | buyer | PASS |
| 5 | skincare | How much is the vitamin C serum 100ml? My budget is 45k and I need it this week, deliver to Surulere | 7 | buyer | buyer | PASS |
| 6 | skincare | Price? | -2 | time waster | time waster | PASS |
| 7 | skincare | I will get back to you, let me think about it | -1 | time waster | time waster | PASS |
| 8 | fashion | Do you have the two piece set in UK 12? I need it for Friday, send account details, I can pay now | 7 | buyer | buyer | PASS |
| 9 | fashion | Too expensive, can you reduce it? | -2 | time waster | time waster | PASS |
| 10 | gadgets | I need the iPhone 13 128gb, how do I pay, deliver to Abuja today | 8 | buyer | buyer | PASS |
| 11 | gadgets | Hi | -2 | time waster | time waster | PASS |
| 12 | gadgets | How much is it | -2 | time waster | time waster | PASS |
| 13 | hair | Send your account, I want to pay for the HD lace frontal now | 5 | buyer | buyer | PASS |
| 14 | skincare | What is your last price, can you reduce the cream | 0 | time waster | time waster | PASS |

## Reasons given by the filter

- #1 (buyer): ready to pay or deposit, urgent timing, delivery location given, specific product named
- #2 (time waster): only asking how much
- #3 (time waster): specific product named, haggling on price
- #4 (buyer): ready to pay or deposit, delivery location given, specific product named
- #5 (buyer): budget mentioned, urgent timing, delivery location given, specific product named
- #6 (time waster): only asking how much
- #7 (time waster): stalling
- #8 (buyer): ready to pay or deposit, urgent timing, specific product named
- #9 (time waster): haggling on price
- #10 (buyer): ready to pay or deposit, urgent timing, delivery location given, specific product named
- #11 (time waster): greeting only
- #12 (time waster): only asking how much
- #13 (buyer): ready to pay or deposit, specific product named
- #14 (time waster): specific product named, haggling on price

## Daily digest after the run

```
Daily digest, vendor enquiry filter.
Total enquiries: 16. Real buyers: 7. Parked: 9.
By vendor: hair 7, skincare 4, fashion 2, gadgets 3

Real buyers to follow up:
- Adaeze (hair, score 8): Hi, how much is the 26 inch bone straight with frontal? I need it for Saturday, I am in Lekki, I can pay now
- Adaeze (hair, score 8): Hi, how much is the 26 inch bone straight with frontal? I need it for Saturday, I am in Lekki, I can pay now
- Tolu (hair, score 6): I want the 22 inch DD bone straight, send your account, I will pay now, deliver to Ikeja
- Kemi (skincare, score 7): How much is the vitamin C serum 100ml? My budget is 45k and I need it this week, deliver to Surulere
- Ngozi (fashion, score 7): Do you have the two piece set in UK 12? I need it for Friday, send account details, I can pay now
- Seyi (gadgets, score 8): I need the iPhone 13 128gb, how do I pay, deliver to Abuja today
- Ife (hair, score 5): Send your account, I want to pay for the HD lace frontal now

Parked, no staff time needed: 9 enquiries answered with the price list.
```

Digest counts: total 16, buyers 7, parked 9.
