---
tags: [reference, function, cmsis]
status: stub
gen: fe5e5a7f73c9
---
# __LDRBT

**LDRT Unprivileged (8 bit)**

```c
uint8_t __LDRBT(volatile uint8_t *ptr);
```

Executes a Unprivileged LDRT instruction for 8 bit value.

## Parameters
- `ptr`: Pointer to data \return value of type uint8_t at (ptr)

## Returns
value of type uint8_t at (*ptr)

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
