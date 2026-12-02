---
tags: [reference, function, cmsis]
status: stub
gen: 2dd7b6342635
---
# __ISB

**Instruction Synchronization Barrier**

```c
void __ISB(void);
```

Instruction Synchronization Barrier flushes the pipeline in the processor, so that all instructions following the ISB are fetched from cache or memory, after the instruction has been completed.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
