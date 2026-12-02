---
tags: [reference, function, cmsis]
status: stub
gen: 0a1b9cb1ac29
---
# __TZ_set_SP_NS

**Set Stack Pointer (non-secure)**

```c
void __TZ_set_SP_NS(uint32_t topOfStack);
```

Assigns the given value to the non-secure Stack Pointer (SP) when in secure state.

## Parameters
- `topOfStack`: Stack Pointer value to set

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
