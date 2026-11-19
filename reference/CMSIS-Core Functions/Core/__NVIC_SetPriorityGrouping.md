---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_SetPriorityGrouping"]
gen: 19751c91495d
---
# __NVIC_SetPriorityGrouping

**Set Priority Grouping**

```c
void __NVIC_SetPriorityGrouping(uint32_t PriorityGroup);
```

Sets the priority grouping field using the required unlock sequence. The parameter PriorityGroup is assigned to the field SCB->AIRCR [10:8] PRIGROUP field. Only values from 0..7 are used. In case of a conflict between priority grouping and available priority bits (__NVIC_PRIO_BITS), the smallest possible priority group is set.

## Parameters
- `PriorityGroup`: Priority grouping field.

Usually called through: `NVIC_SetPriorityGrouping`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
