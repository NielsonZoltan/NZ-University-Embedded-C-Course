---
tags: [index, algorithms]
status: index
gen: 320c268b0bfb
---
# Data Structures and Algorithms - Index

The data structures firmware actually uses: fixed-size, allocation-free, and fast enough for interrupts.

## Structures
- [[Data Structure]]: A way of organising data for the operations you need
- [[Queue (data structure)]]: First in, first out
- [[Stack (data structure)]]: Last in, first out
- [[Linked List]]: Nodes each pointing to the next
- [[Intrusive Linked List]]: A list where the link pointers live inside the objects themselves, so no extra allocation is needed
- [[Doubly Linked List]]: Nodes with both next and previous pointers, for O(1) removal
- [[Hash Table]]: Maps keys to values via a hash function for fast lookup
- [[Hash Function]]: Maps data to a fixed-size number
- [[Binary Search Tree]]: A tree where left children are smaller and right children larger
- [[Heap (data structure)]]: A tree where each parent is smaller (or larger) than its children: a priority queue
- [[Priority Queue]]: A queue that always returns the most important item first
- [[Bitmap]]: An array of bits, one per item, for flags or allocation
- [[Lookup Array]]: An array indexed directly by a key, e.g
- [[Struct of Arrays]]: Storing each field in its own array, which can be faster to process than an array of structs
- [[Fixed-Size Pool Allocator]]: Hands out equal blocks from a static array using a free list
- [[Free List]]: A linked list of unused blocks

## Algorithms
- [[Algorithm]]: A step-by-step procedure for solving a problem
- [[Big O Notation]]: How time or memory grows with input size: O(1), O(log n), O(n), O(n²)
- [[Linear Search]]: Checking each element in turn: O(n)
- [[Binary Search]]: Halving a sorted array each step: O(log n)
- [[Sorting Algorithm]]: Putting items in order: insertion sort for small arrays, quicksort or merge sort for big ones
- [[Insertion Sort]]: Simple O(n²) sort that is fast for small or nearly sorted arrays
- [[Bubble Sort]]: The textbook O(n²) sort: swap neighbours until sorted
- [[Recursion vs Iteration]]: Firmware usually prefers loops to recursion because stack depth must be bounded
- [[String Parsing]]: Splitting and converting text, e.g
- [[Tokeniser]]: Splitting input into words or symbols
- [[Checksum Algorithms]]: Sum, XOR, Fletcher, Adler and CRC: increasing strength at increasing cost
- [[Run-Length Encoding]]: Compressing repeated values as (value, count)
- [[Compression]]: Making data smaller: RLE, LZ-family algorithms like heatshrink for MCUs
- [[Debounce Algorithm]]: Counting or shift-register methods to accept a stable input
- [[Rate Limiting]]: Allowing an action at most N times per period
- [[Hysteresis Algorithm]]: Using different thresholds for turning on and off
- [[Bit Twiddling Hacks]]: Clever bitwise tricks like testing a power of two or counting bits

## Related
- [[Firmware - Map]]
