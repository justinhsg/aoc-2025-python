# Day 1

## Part 1

Relatively simple, just count from the back, and keep track of the highest and the second highest number seen.

## Part 2

Make it into an array of length 12. Then, moving from the back, if the next digit is >= arr[0], then set arr[0] to the digit, and consider if arr[0] is greater than or equal to arr[1], and replace arr[1] if so. This action 'bubbles' until 'evicted' arr[i] is less than arr[i+1].
