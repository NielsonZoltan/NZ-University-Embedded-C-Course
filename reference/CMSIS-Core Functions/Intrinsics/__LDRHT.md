---
tags: [reference, function, cmsis]
status: stub
gen: a572a366a385
---
# __LDRHT

**LDRT Unprivileged (16 bit)**

```c
uint16_t __LDRHT(volatile uint16_t *ptr);
```

Executes a Unprivileged LDRT instruction for 16 bit values.

## Parameters
- `ptr`: Pointer to data \return value of type uint16_t at (ptr)

## Returns
value of type uint16_t at (*ptr)

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
