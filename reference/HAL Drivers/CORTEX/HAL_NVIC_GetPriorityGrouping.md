---
tags: [reference, function, hal, module-cortex]
status: stub
gen: aedd75b329bd
---
# HAL_NVIC_GetPriorityGrouping

**Get the priority grouping field from the NVIC Interrupt Controller.**

```c
uint32_t HAL_NVIC_GetPriorityGrouping(void);
```

## Returns
Priority grouping field (SCB->AIRCR [10:8] PRIGROUP field)

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
