---
tags: [reference, function, cmsis]
status: stub
gen: ee512e4ff26c
---
# SCB_InvalidateICache_by_Addr

**I-Cache Invalidate by address**

```c
void SCB_InvalidateICache_by_Addr(volatile void *addr, int32_t isize);
```

Invalidates I-Cache for the given address. I-Cache is invalidated starting from a 32 byte aligned address in 32 byte granularity. I-Cache memory blocks which are part of given address + given size are invalidated.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `armv7m_cachel1.h`
