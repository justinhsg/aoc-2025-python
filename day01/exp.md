# Day 1

## Part 1

Relatively simple, just subtract / add with modulo

## Part 2

Spent way too long trying to be clever for this, kept running into off-by-ones or edge-cases.

Approach:

1. Based on the absolute number of clicks, get the quotient and remainder from dividing by 100
2. Add quotient to the answer, and add/subtract the remainder from the current position
3. Determine if 0 or 100 is 'crossed', and add 1 more to the answer if so.
   * Edge case: if the previous position was 0, do not add 1 to avoid double-counting
4. Take modulo 100 again
