---
tags: [reference, function, cmsis]
status: stub
gen: 6c1a54614797
---
# __LDA

**Load-Acquire (32 bit)**

```c
uint32_t __LDA(volatile uint32_t *ptr);
```

Executes a LDA instruction for 32 bit values.

## Parameters
- `ptr`: Pointer to data \return value of type uint32_t at (ptr)

## Returns
value of type uint32_t at (*ptr)

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
