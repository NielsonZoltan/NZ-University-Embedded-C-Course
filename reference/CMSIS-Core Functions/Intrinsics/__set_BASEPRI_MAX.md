---
tags: [reference, function, cmsis]
status: stub
gen: 68b358a4169b
---
# __set_BASEPRI_MAX

**Set Base Priority with condition**

```c
void __set_BASEPRI_MAX(uint32_t basePri);
```

Assigns the given value to the Base Priority register only if BASEPRI masking is disabled, or the new value increases the BASEPRI priority level.

## Parameters
- `basePri`: Base Priority value to set

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
