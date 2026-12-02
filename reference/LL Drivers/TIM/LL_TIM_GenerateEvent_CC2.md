---
tags: [reference, function, ll, module-tim]
status: stub
gen: 790b9b426a1d
---
# LL_TIM_GenerateEvent_CC2

**Generate Capture/Compare 2 event.**

```c
void LL_TIM_GenerateEvent_CC2(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_EGR.CC2G]] (`EGR` `CC2G`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
