---
tags: [reference, function, cmsis]
status: stub
gen: 6b7ba3668f61
---
# __TZ_set_PSP_NS

**Set Process Stack Pointer (non-secure)**

```c
void __TZ_set_PSP_NS(uint32_t topOfProcStack);
```

Assigns the given value to the non-secure Process Stack Pointer (PSP) when in secure state.

## Parameters
- `topOfProcStack`: Process Stack Pointer value to set

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
