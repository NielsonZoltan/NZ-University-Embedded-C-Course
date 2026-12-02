---
tags: [reference, function, ll, module-tim]
status: stub
gen: 2bbbd8753d3f
---
# LL_TIM_SetBreakInputSourcePolarity

**Set the polarity of the break signal for the timer break input.**

```c
void LL_TIM_SetBreakInputSourcePolarity(TIM_TypeDef *TIMx, uint32_t BreakInput, uint32_t Source, uint32_t Polarity);
```

## Parameters
- `TIMx`: Timer instance
- `BreakInput`: This parameter can be one of the following values: LL_TIM_BREAK_INPUT_BKIN LL_TIM_BREAK_INPUT_BKIN2
- `Source`: This parameter can be one of the following values: LL_TIM_BKIN_SOURCE_BKIN LL_TIM_BKIN_SOURCE_BKCOMP1 LL_TIM_BKIN_SOURCE_BKCOMP2
- `Polarity`: This parameter can be one of the following values: LL_TIM_BKIN_POLARITY_LOW LL_TIM_BKIN_POLARITY_HIGH

## Returns
None

## Notes from ST
- Macro IS_TIM_BREAKSOURCE_INSTANCE(TIMx) can be used to check whether or not a timer instance allows for break input selection.

## Registers it touches
- [[TIM1_OR3.BK2CMP2P]] (`OR3` `BK2CMP2P`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
