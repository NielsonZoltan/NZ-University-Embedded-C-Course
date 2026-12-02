---
tags: [reference, function, ll, module-tim]
status: stub
gen: 73bdc8f0ac09
---
# LL_TIM_GenerateEvent_CC4

**Generate Capture/Compare 4 event.**

```c
void LL_TIM_GenerateEvent_CC4(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_EGR.CC4G]] (`EGR` `CC4G`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
