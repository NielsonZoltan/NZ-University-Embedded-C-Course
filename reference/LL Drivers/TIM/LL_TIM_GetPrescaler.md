---
tags: [reference, function, ll, module-tim]
status: stub
gen: 033951636344
---
# LL_TIM_GetPrescaler

**Get the prescaler value.**

```c
uint32_t LL_TIM_GetPrescaler(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
Prescaler value between Min_Data=0 and Max_Data=65535

## Registers it touches
- [[TIM1_PSC.PSC]] (`PSC` `PSC`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
