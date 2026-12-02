---
tags: [reference, function, ll, module-tim]
status: stub
gen: e84b156430a6
---
# LL_TIM_GenerateEvent_BRK

**Generate break event.**

```c
void LL_TIM_GenerateEvent_BRK(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_EGR.BG]] (`EGR` `BG`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
