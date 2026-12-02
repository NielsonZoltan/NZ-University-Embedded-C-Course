---
tags: [reference, function, ll, module-tim]
status: stub
gen: c4e0615b730b
---
# LL_TIM_Init

**Configure the TIMx time base unit.**

```c
ErrorStatus LL_TIM_Init(TIM_TypeDef *TIMx, const LL_TIM_InitTypeDef *TIM_InitStruct);
```

## Parameters
- `TIMx`: Timer Instance
- `TIM_InitStruct`: pointer to a @ref LL_TIM_InitTypeDef structure (TIMx time base unit configuration data structure)

## Returns
An ErrorStatus enumeration value: - SUCCESS: TIMx registers are de-initialized - ERROR: not applicable

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
