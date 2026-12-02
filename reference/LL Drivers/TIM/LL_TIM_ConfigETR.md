---
tags: [reference, function, ll, module-tim]
status: stub
gen: 8d5a7540bebb
---
# LL_TIM_ConfigETR

**Configure the external trigger (ETR) input.**

```c
void LL_TIM_ConfigETR(TIM_TypeDef *TIMx, uint32_t ETRPolarity, uint32_t ETRPrescaler, uint32_t ETRFilter);
```

## Parameters
- `TIMx`: Timer instance
- `ETRPolarity`: This parameter can be one of the following values: LL_TIM_ETR_POLARITY_NONINVERTED LL_TIM_ETR_POLARITY_INVERTED
- `ETRPrescaler`: This parameter can be one of the following values: LL_TIM_ETR_PRESCALER_DIV1 LL_TIM_ETR_PRESCALER_DIV2 LL_TIM_ETR_PRESCALER_DIV4 LL_TIM_ETR_PRESCALER_DIV8
- `ETRFilter`: This parameter can be one of the following values: LL_TIM_ETR_FILTER_FDIV1 LL_TIM_ETR_FILTER_FDIV1_N2 LL_TIM_ETR_FILTER_FDIV1_N4 LL_TIM_ETR_FILTER_FDIV1_N8 LL_TIM_ETR_FILTER_FDIV2_N6 LL_TIM_ETR_FILTER_FDIV2_N8 LL_TIM_ETR_FILTER_FDIV4_N6 LL_TIM_ETR_FILTER_FDIV4_N8 LL_TIM_ETR_FILTER_FDIV8_N6 LL_TIM_ETR_FILTER_FDIV8_N8 LL_TIM_ETR_FILTER_FDIV16_N5 LL_TIM_ETR_FILTER_FDIV16_N6 LL_TIM_ETR_FILTER_FDIV16_N8 LL_TIM_ETR_FILTER_FDIV32_N5 LL_TIM_ETR_FILTER_FDIV32_N6 LL_TIM_ETR_FILTER_FDIV32_N8

## Returns
None

## Notes from ST
- Macro IS_TIM_ETR_INSTANCE(TIMx) can be used to check whether or not a timer instance provides an external trigger input.

## Registers it touches
- [[TIM1_SMCR.ETF]] (`SMCR` `ETF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
