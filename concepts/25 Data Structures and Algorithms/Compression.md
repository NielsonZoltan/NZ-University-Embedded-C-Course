---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Compression

## The idea
Making data smaller: RLE, LZ-family algorithms like heatshrink for MCUs.

## Why it matters
Compression trades CPU time for flash, RAM or link bandwidth. Most desktop libraries assume megabytes of RAM, so firmware uses small LZ variants with a fixed, small window that run in a few hundred bytes.

## In our designs
- Good targets: log data before storing it, firmware images sent over a slow radio, lookup tables in flash.
- Check the worst case: incompressible data grows slightly, so size buffers for that.

## Related
- [[Run-Length Encoding]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why does a small window size matter for MCU compression?
- What happens to the size of random data after compression?

## My notes


## Sources
- heatshrink (LZSS for embedded systems), github.com/atomicobject/heatshrink (README).
- LZ77: Ziv and Lempel, *A Universal Algorithm for Sequential Data Compression*, IEEE Trans. Information Theory, 1977.
