---
tags: [reference, function, ll, module-tim]
status: stub
gen: 8eeafdb3cd12
---
# LL_TIM_OC_SetIdleState

**Set the IDLE state of an output channel**

```c
void LL_TIM_OC_SetIdleState(TIM_TypeDef *TIMx, uint32_t Channel, uint32_t IdleState);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH1N LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH2N LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH3N LL_TIM_CHANNEL_CH4 LL_TIM_CHANNEL_CH5 LL_TIM_CHANNEL_CH6
- `IdleState`: This parameter can be one of the following values: LL_TIM_OCIDLESTATE_LOW LL_TIM_OCIDLESTATE_HIGH

## Returns
None

## Notes from ST
- This function is significant only for the timer instances supporting the break feature. Macro IS_TIM_BREAK_INSTANCE(TIMx) can be used to check whether or not a timer instance provides a break input.

## Registers it touches
- [[TIM1_CR2]] (`CR2` `OIS6`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
