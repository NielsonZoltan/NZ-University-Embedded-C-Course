---
tags: [reference, function, cmsis]
status: stub
gen: 23137606dee8
---
# __STLEXB

**Store-Release Exclusive (8 bit)**

```c
uint32_t __STLEXB(uint8_t value, volatile uint8_t *ptr);
```

Executes a STLB exclusive instruction for 8 bit values.

## Parameters
- `value`: Value to store \param [in] ptr Pointer to location \return 0 Function succeeded \return 1 Function failed

## Returns
0 Function succeeded \return 1 Function failed

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
