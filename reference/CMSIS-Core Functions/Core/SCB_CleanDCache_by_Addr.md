---
tags: [reference, function, cmsis]
status: stub
gen: 384b29ffa6b3
---
# SCB_CleanDCache_by_Addr

**D-Cache Clean by address**

```c
void SCB_CleanDCache_by_Addr(volatile void *addr, int32_t dsize);
```

Cleans D-Cache for the given address D-Cache is cleaned starting from a 32 byte aligned address in 32 byte granularity. D-Cache memory blocks which are part of given address + given size are cleaned.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `armv7m_cachel1.h`
