---
tags: [reference, function, hal, module-cortex]
status: stub
gen: 25d50b9053d3
---
# HAL_NVIC_GetPriority

**Get the priority of an interrupt.**

```c
void HAL_NVIC_GetPriority(IRQn_Type IRQn, uint32_t PriorityGroup, uint32_t *pPreemptPriority, uint32_t *pSubPriority);
```

## Parameters
- `IRQn`: : External interrupt number. This parameter can be an enumerator of IRQn_Type enumeration (For the complete STM32 Devices IRQ Channels list, please refer to the appropriate CMSIS device file (stm32l4xxxx.h))
- `PriorityGroup`: : the priority grouping bits length. This parameter can be one of the following values: NVIC_PRIORITYGROUP_0: 0 bit for pre-emption priority, 4 bits for subpriority NVIC_PRIORITYGROUP_1: 1 bit for pre-emption priority, 3 bits for subpriority NVIC_PRIORITYGROUP_2: 2 bits for pre-emption priority, 2 bits for subpriority NVIC_PRIORITYGROUP_3: 3 bits for pre-emption priority, 1 bit for subpriority NVIC_PRIORITYGROUP_4: 4 bits for pre-emption priority, 0 bit for subpriority
- `pPreemptPriority`: : Pointer on the Preemptive priority value (starting from 0).
- `pSubPriority`: : Pointer on the Subpriority value (starting from 0).

## Returns
None

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
