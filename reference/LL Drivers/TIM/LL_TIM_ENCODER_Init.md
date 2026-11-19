---
tags: [reference, function, ll, module-tim]
status: stub
gen: 750cea2e149f
---
# LL_TIM_ENCODER_Init

**Configure the encoder interface of the timer instance.**

```c
ErrorStatus LL_TIM_ENCODER_Init(TIM_TypeDef *TIMx, const LL_TIM_ENCODER_InitTypeDef *TIM_EncoderInitStruct);
```

## Parameters
- `TIMx`: Timer Instance
- `TIM_EncoderInitStruct`: pointer to a @ref LL_TIM_ENCODER_InitTypeDef structure (TIMx encoder interface configuration data structure)

## Returns
An ErrorStatus enumeration value: - SUCCESS: TIMx registers are de-initialized - ERROR: not applicable

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
