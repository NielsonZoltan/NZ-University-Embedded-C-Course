---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_GetPriorityGrouping"]
gen: 0a9b36ae6a32
---
# __NVIC_GetPriorityGrouping

**Get Priority Grouping**

```c
uint32_t __NVIC_GetPriorityGrouping(void);
```

Reads the priority grouping field from the NVIC Interrupt Controller.

## Returns
Priority grouping field (SCB->AIRCR [10:8] PRIGROUP field).

Usually called through: `NVIC_GetPriorityGrouping`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
