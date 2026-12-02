---
tags: [reference, function, cmsis]
status: stub
gen: 8779e246a6c0
---
# SCB_InvalidateDCache_by_Addr

**D-Cache Invalidate by address**

```c
void SCB_InvalidateDCache_by_Addr(volatile void *addr, int32_t dsize);
```

Invalidates D-Cache for the given address. D-Cache is invalidated starting from a 32 byte aligned address in 32 byte granularity. D-Cache memory blocks which are part of given address + given size are invalidated.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `armv7m_cachel1.h`
