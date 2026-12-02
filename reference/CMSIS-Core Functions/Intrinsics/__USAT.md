---
tags: [reference, function, cmsis]
status: stub
gen: 23701a6d2638
---
# __USAT

**Unsigned Saturate**

```c
uint32_t __USAT(int32_t val, uint32_t sat);
```

Saturates an unsigned value.

## Parameters
- `value`: Value to be saturated \param [in] sat Bit position to saturate to (0..31) \return Saturated value

## Returns
Saturated value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
