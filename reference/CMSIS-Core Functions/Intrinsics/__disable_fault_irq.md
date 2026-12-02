---
tags: [reference, function, cmsis]
status: stub
gen: 155005481147
---
# __disable_fault_irq

**Disable FIQ**

```c
void __disable_fault_irq(void);
```

Disables FIQ interrupts by setting special-purpose register FAULTMASK. Can only be executed in Privileged modes.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
