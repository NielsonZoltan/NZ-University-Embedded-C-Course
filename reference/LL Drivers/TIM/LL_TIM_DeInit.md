---
tags: [reference, function, ll, module-tim]
status: stub
gen: 880e1c1b5660
---
# LL_TIM_DeInit

**Set TIMx registers to their reset values.**

```c
ErrorStatus LL_TIM_DeInit(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: TIMx registers are de-initialized - ERROR: invalid TIMx instance

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
