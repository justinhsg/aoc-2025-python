# Day 8

## Part 1

Really wanted to avoid using MST / Prim's / Kruskal's algorithm here, so I used a maxheap of size 1000 (or 10 for the example), and push/popped when encountering an edge smaller the the top of the max heap.

## Part 2

Found that the puzzle really wanted an MST algorithm in the end, so used Prim's algorithm as it was supposed to be faster on denser graphs. Upon further reading this is only true if the heap implementation used was a fibonacci heap, which was not the case. Switching to use a very basic Kruskal's algorithm (sol 2) turned out to be faster, even though the complexity for both is O(n^2 logn)