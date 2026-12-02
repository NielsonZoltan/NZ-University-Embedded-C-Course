---
tags: [reference, function, cmsis]
status: stub
gen: b82aa5d0e119
---
# __LDREXW

**LDR Exclusive (32 bit)**

```c
uint32_t __LDREXW(volatile uint32_t *addr);
```

Executes a exclusive LDR instruction for 32 bit values.

## Parameters
- `ptr`: Pointer to data \return value of type uint32_t at (ptr)

## Returns
value of type uint32_t at (*ptr)

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
