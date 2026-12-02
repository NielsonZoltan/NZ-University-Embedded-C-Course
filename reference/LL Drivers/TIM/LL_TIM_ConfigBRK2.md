---
tags: [reference, function, ll, module-tim]
status: stub
gen: da0f97a766ac
---
# LL_TIM_ConfigBRK2

**Configure the break 2 input.**

```c
void LL_TIM_ConfigBRK2(TIM_TypeDef *TIMx, uint32_t Break2Polarity, uint32_t Break2Filter);
```

## Parameters
- `TIMx`: Timer instance
- `Break2Polarity`: This parameter can be one of the following values: LL_TIM_BREAK2_POLARITY_LOW LL_TIM_BREAK2_POLARITY_HIGH
- `Break2Filter`: This parameter can be one of the following values: LL_TIM_BREAK2_FILTER_FDIV1 LL_TIM_BREAK2_FILTER_FDIV1_N2 LL_TIM_BREAK2_FILTER_FDIV1_N4 LL_TIM_BREAK2_FILTER_FDIV1_N8 LL_TIM_BREAK2_FILTER_FDIV2_N6 LL_TIM_BREAK2_FILTER_FDIV2_N8 LL_TIM_BREAK2_FILTER_FDIV4_N6 LL_TIM_BREAK2_FILTER_FDIV4_N8 LL_TIM_BREAK2_FILTER_FDIV8_N6 LL_TIM_BREAK2_FILTER_FDIV8_N8 LL_TIM_BREAK2_FILTER_FDIV16_N5 LL_TIM_BREAK2_FILTER_FDIV16_N6 LL_TIM_BREAK2_FILTER_FDIV16_N8 LL_TIM_BREAK2_FILTER_FDIV32_N5 LL_TIM_BREAK2_FILTER_FDIV32_N6 LL_TIM_BREAK2_FILTER_FDIV32_N8

## Returns
None

## Notes from ST
- Macro IS_TIM_BKIN2_INSTANCE(TIMx) can be used to check whether or not a timer instance provides a second break input.

## Registers it touches
- [[TIM1_BDTR.BK2F]] (`BDTR` `BK2F`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
