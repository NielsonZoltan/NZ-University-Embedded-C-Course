---
tags: [reference, function, hal, module-tim]
status: stub
gen: ad596dcba689
---
# HAL_TIMEx_RemapConfig

**Configures the TIMx Remapping input capabilities.**

```c
HAL_StatusTypeDef HAL_TIMEx_RemapConfig(TIM_HandleTypeDef *htim, uint32_t Remap);
```

## Parameters
- `htim`: TIM handle.
- `Remap`: specifies the TIM remapping source.

## Returns
HAL status

## Notes from ST
- When field4 is set to TIM_TIM1_ETR_COMP1 or TIM_TIM1_ETR_COMP2 field1 and field2 values are not significant
- When field3 is set to TIM_TIM1_ETR_COMP1 or TIM_TIM1_ETR_COMP2 field1 values is not significant
- When field4 is set to TIM_TIM8_ETR_COMP1 or TIM_TIM8_ETR_COMP2 field1 and field2 values are not significant

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
