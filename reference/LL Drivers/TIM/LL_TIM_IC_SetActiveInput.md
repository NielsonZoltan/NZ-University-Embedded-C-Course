---
tags: [reference, function, ll, module-tim]
status: stub
gen: e2f539ac6d01
---
# LL_TIM_IC_SetActiveInput

**Set the active input.**

```c
void LL_TIM_IC_SetActiveInput(TIM_TypeDef *TIMx, uint32_t Channel, uint32_t ICActiveInput);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4
- `ICActiveInput`: This parameter can be one of the following values: LL_TIM_ACTIVEINPUT_DIRECTTI LL_TIM_ACTIVEINPUT_INDIRECTTI LL_TIM_ACTIVEINPUT_TRC

## Returns
None

## Registers it touches
- `CCMR2` `CC4S`

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
