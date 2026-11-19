---
tags: [reference, function, cmsis]
status: stub
gen: b248877deb1b
---
# __SSAT

**Signed Saturate**

```c
int32_t __SSAT(int32_t val, uint32_t sat);
```

Saturates a signed value.

## Parameters
- `value`: Value to be saturated \param [in] sat Bit position to saturate to (1..32) \return Saturated value

## Returns
Saturated value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
