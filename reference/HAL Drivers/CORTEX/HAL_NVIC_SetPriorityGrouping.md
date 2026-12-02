---
tags: [reference, function, hal, module-cortex]
status: stub
gen: 04dc23630411
---
# HAL_NVIC_SetPriorityGrouping

**Set the priority grouping field (pre-emption priority and subpriority) using the required unlock sequence.**

```c
void HAL_NVIC_SetPriorityGrouping(uint32_t PriorityGroup);
```

## Parameters
- `PriorityGroup`: : The priority grouping bits length. This parameter can be one of the following values: NVIC_PRIORITYGROUP_0: 0 bit for pre-emption priority, 4 bits for subpriority NVIC_PRIORITYGROUP_1: 1 bit for pre-emption priority, 3 bits for subpriority NVIC_PRIORITYGROUP_2: 2 bits for pre-emption priority, 2 bits for subpriority NVIC_PRIORITYGROUP_3: 3 bits for pre-emption priority, 1 bit for subpriority NVIC_PRIORITYGROUP_4: 4 bits for pre-emption priority, 0 bit for subpriority

## Returns
None

## Notes from ST
- When the NVIC_PriorityGroup_0 is selected, IRQ pre-emption is no more possible. The pending IRQ priority will be managed only by the subpriority.

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
