---
tags: [reference, function, ll, module-tim]
status: stub
gen: 0d8157b25faf
---
# LL_TIM_IC_SetFilter

**Set the input filter duration.**

```c
void LL_TIM_IC_SetFilter(TIM_TypeDef *TIMx, uint32_t Channel, uint32_t ICFilter);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4
- `ICFilter`: This parameter can be one of the following values: LL_TIM_IC_FILTER_FDIV1 LL_TIM_IC_FILTER_FDIV1_N2 LL_TIM_IC_FILTER_FDIV1_N4 LL_TIM_IC_FILTER_FDIV1_N8 LL_TIM_IC_FILTER_FDIV2_N6 LL_TIM_IC_FILTER_FDIV2_N8 LL_TIM_IC_FILTER_FDIV4_N6 LL_TIM_IC_FILTER_FDIV4_N8 LL_TIM_IC_FILTER_FDIV8_N6 LL_TIM_IC_FILTER_FDIV8_N8 LL_TIM_IC_FILTER_FDIV16_N5 LL_TIM_IC_FILTER_FDIV16_N6 LL_TIM_IC_FILTER_FDIV16_N8 LL_TIM_IC_FILTER_FDIV32_N5 LL_TIM_IC_FILTER_FDIV32_N6 LL_TIM_IC_FILTER_FDIV32_N8

## Returns
None

## Registers it touches
- `CCMR2` `IC4F`

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
