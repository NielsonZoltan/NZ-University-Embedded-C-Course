---
tags: [reference, function, cmsis]
status: stub
gen: 8baa3bef9d79
---
# __TZ_set_MSP_NS

**Set Main Stack Pointer (non-secure)**

```c
void __TZ_set_MSP_NS(uint32_t topOfMainStack);
```

Assigns the given value to the non-secure Main Stack Pointer (MSP) when in secure state.

## Parameters
- `topOfMainStack`: Main Stack Pointer value to set

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
