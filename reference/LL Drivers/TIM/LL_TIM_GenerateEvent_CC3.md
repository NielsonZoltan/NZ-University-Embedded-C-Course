---
tags: [reference, function, ll, module-tim]
status: stub
gen: df9530cfb199
---
# LL_TIM_GenerateEvent_CC3

**Generate Capture/Compare 3 event.**

```c
void LL_TIM_GenerateEvent_CC3(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_EGR.CC3G]] (`EGR` `CC3G`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
