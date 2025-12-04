# Day 2

## Part 1

Went on a whole overcomplicated strategy of accounting for different digit lengths in the ranges all at one go, which in the end gave way to a more elegant part 2 solution.

## Part 2

Segment the ranges into sub-ranges where all the numbers have equal number of digits.

For each sub-range, then just try each substring length up to half of the start:

1. If the length of the string does not divide cleanly by the substring length, skip
2. Take the substring, and repeat it sufficient number of times to match the length of the whole string
3. If the repeated substring is within the range, add it to a set
4. Add 1 to the substring. If this exceeds the corresponding substring of the exit boundary, quit the iteration. (e.g. for range 2251 - 5912, try all substrings from 22-59 inclusive)


Part 1 can be filtered out by only considering the substrings which are exactly half the length of the full string
