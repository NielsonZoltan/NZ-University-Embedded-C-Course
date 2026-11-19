---
tags: [reference, function, cmsis]
status: stub
gen: 3da7b40e2644
---
# SCB_CleanInvalidateDCache_by_Addr

**D-Cache Clean and Invalidate by address**

```c
void SCB_CleanInvalidateDCache_by_Addr(volatile void *addr, int32_t dsize);
```

Cleans and invalidates D_Cache for the given address D-Cache is cleaned and invalidated starting from a 32 byte aligned address in 32 byte granularity. D-Cache memory blocks which are part of given address + given size are cleaned and invalidated.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `armv7m_cachel1.h`
