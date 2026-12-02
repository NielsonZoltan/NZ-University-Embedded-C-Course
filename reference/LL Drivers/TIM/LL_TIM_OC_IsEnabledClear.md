---
tags: [reference, function, ll, module-tim]
status: stub
gen: 3937e923fb57
---
# LL_TIM_OC_IsEnabledClear

**Indicates clearing the output channel on an external event is enabled for the output channel.**

```c
uint32_t LL_TIM_OC_IsEnabledClear(const TIM_TypeDef *TIMx, uint32_t Channel);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4 LL_TIM_CHANNEL_CH5 LL_TIM_CHANNEL_CH6

## Returns
State of bit (1 or 0).

## Notes from ST
- This function enables clearing the output channel on an external event.
- This function can only be used in Output compare and PWM modes. It does not work in Forced mode.
- Macro IS_TIM_OCXREF_CLEAR_INSTANCE(TIMx) can be used to check whether or not a timer instance can clear the OCxREF signal on an external event.

## Registers it touches
- `CCMR3` `OC6CE`

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
