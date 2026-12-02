---
tags: [reference, function, cmsis]
status: stub
gen: f1873a44c656
---
# __LDAB

**Load-Acquire (8 bit)**

```c
uint8_t __LDAB(volatile uint8_t *ptr);
```

Executes a LDAB instruction for 8 bit value.

## Parameters
- `ptr`: Pointer to data \return value of type uint8_t at (ptr)

## Returns
value of type uint8_t at (*ptr)

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
