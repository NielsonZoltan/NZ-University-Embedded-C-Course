---
tags: [reference, function, cmsis]
status: stub
gen: 7986ed2eb483
---
# __LDAEXB

**Load-Acquire Exclusive (8 bit)**

```c
uint8_t __LDAEXB(volatile uint8_t *ptr);
```

Executes a LDAB exclusive instruction for 8 bit value.

## Parameters
- `ptr`: Pointer to data \return value of type uint8_t at (ptr)

## Returns
value of type uint8_t at (*ptr)

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
