---
tags: [reference, function, ll, module-tim]
status: stub
gen: f49d5cca3c8d
---
# LL_TIM_OC_GetMode

**Get the output compare mode of an output channel.**

```c
uint32_t LL_TIM_OC_GetMode(const TIM_TypeDef *TIMx, uint32_t Channel);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4 LL_TIM_CHANNEL_CH5 LL_TIM_CHANNEL_CH6

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CCMR3` `OC6M`

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
