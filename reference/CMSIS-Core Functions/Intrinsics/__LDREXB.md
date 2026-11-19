---
tags: [reference, function, cmsis]
status: stub
gen: c0a48eb98954
---
# __LDREXB

**LDR Exclusive (8 bit)**

```c
uint8_t __LDREXB(volatile uint8_t *addr);
```

Executes a exclusive LDR instruction for 8 bit value.

## Parameters
- `ptr`: Pointer to data \return value of type uint8_t at (ptr)

## Returns
value of type uint8_t at (*ptr)

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
