---
tags: [reference, function, cmsis]
status: stub
gen: 80335f80b210
---
# __STLEX

**Store-Release Exclusive (32 bit)**

```c
uint32_t __STLEX(uint32_t value, volatile uint32_t *ptr);
```

Executes a STL exclusive instruction for 32 bit values.

## Parameters
- `value`: Value to store \param [in] ptr Pointer to location \return 0 Function succeeded \return 1 Function failed

## Returns
0 Function succeeded \return 1 Function failed

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
