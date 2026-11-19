---
tags: [reference, function, cmsis]
status: stub
gen: 37263938c112
---
# __LDAEXH

**Load-Acquire Exclusive (16 bit)**

```c
uint16_t __LDAEXH(volatile uint16_t *ptr);
```

Executes a LDAH exclusive instruction for 16 bit values.

## Parameters
- `ptr`: Pointer to data \return value of type uint16_t at (ptr)

## Returns
value of type uint16_t at (*ptr)

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
