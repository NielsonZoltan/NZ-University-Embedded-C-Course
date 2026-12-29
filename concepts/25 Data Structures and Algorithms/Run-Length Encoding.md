---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Run-Length Encoding

## The idea
Compressing repeated values as (value, count).

## Why it matters
RLE stores runs of the same value as (value, count). It's trivial to encode and decode in a few lines, very effective on data with long runs (bitmaps, display frames, sparse logs), and useless or worse on data without them.

## In our designs
- Good for monochrome display images and fonts in flash.
- Cap the count at the field size (255 for a byte) and handle the worst case, where output can be twice the input.

## Related
- [[Compression]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Encode `AAAABBBCCD` as (value, count) pairs.
- What is RLE's worst-case output size?

## My notes


## Sources
- General practice; see Salomon, *Data Compression: The Complete Reference*, RLE chapter.
