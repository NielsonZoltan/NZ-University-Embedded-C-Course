---
tags: [reference, function, ll, module-tim]
status: stub
gen: 91fcf197f387
---
# LL_TIM_IC_Init

**Configure the TIMx input channel.**

```c
ErrorStatus LL_TIM_IC_Init(TIM_TypeDef *TIMx, uint32_t Channel, const LL_TIM_IC_InitTypeDef *TIM_IC_InitStruct);
```

## Parameters
- `TIMx`: Timer Instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4
- `TIM_IC_InitStruct`: pointer to a @ref LL_TIM_IC_InitTypeDef structure (TIMx input channel configuration data structure)

## Returns
An ErrorStatus enumeration value: - SUCCESS: TIMx output channel is initialized - ERROR: TIMx output channel is not initialized

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
