---
tags: [reference, function, ll, module-tim]
status: stub
gen: 74568c4cd8cf
---
# LL_TIM_IsActiveFlag_CC5

**Indicate whether Capture/Compare 5 interrupt flag (CC5F) is set (Capture/Compare 5 interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_CC5(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.CC5IF]] (`SR` `CC5IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
