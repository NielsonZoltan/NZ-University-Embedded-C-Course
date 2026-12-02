---
tags: [reference, function, cmsis]
status: stub
gen: b80290ca0a92
---
# __STLEXH

**Store-Release Exclusive (16 bit)**

```c
uint32_t __STLEXH(uint16_t value, volatile uint16_t *ptr);
```

Executes a STLH exclusive instruction for 16 bit values.

## Parameters
- `value`: Value to store \param [in] ptr Pointer to location \return 0 Function succeeded \return 1 Function failed

## Returns
0 Function succeeded \return 1 Function failed

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
