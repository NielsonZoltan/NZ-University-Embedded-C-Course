---
tags: [reference, function, ll, module-tim]
status: stub
gen: 1af026240677
---
# LL_TIM_CC_IsEnabledChannel

**Indicate whether channel(s) is(are) enabled.**

```c
uint32_t LL_TIM_CC_IsEnabledChannel(const TIM_TypeDef *TIMx, uint32_t Channels);
```

## Parameters
- `TIMx`: Timer instance
- `Channels`: This parameter can be a combination of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH1N LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH2N LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH3N LL_TIM_CHANNEL_CH4 LL_TIM_CHANNEL_CH5 LL_TIM_CHANNEL_CH6

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_CCER.CC6E]] (`CCER` `CC6E`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
