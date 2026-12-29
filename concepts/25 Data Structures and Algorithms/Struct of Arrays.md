---
tags: [concept, algorithms, group-structures]
status: seed
---
# Struct of Arrays

## The idea
Storing each field in its own array, which can be faster to process than an array of structs.

## Why it matters
Storing each field in its own array (`x[N]`, `y[N]`) instead of an array of structs keeps the data a loop touches contiguous, removes padding, and lets SIMD or DMA process one field at a time.

## In our designs
- Useful for sample buffers (one array per ADC channel, ready for a filter or DSP routine) and for tables where most loops read only one field.
- Array of structs is still easier to read and pass around; switch only where a hot loop benefits.

## Related
- [[Struct]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why can struct of arrays use less memory than an array of structs?
- When is an array of structs the better choice?

## My notes


## Sources
- General practice (data-oriented design); CMSIS-DSP functions take one array per signal: Arm CMSIS-DSP documentation.
