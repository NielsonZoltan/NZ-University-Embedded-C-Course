---
tags: [reference, function, ll, module-tim]
status: stub
gen: 6f1280a5f399
---
# LL_TIM_ClearFlag_COM

**Clear the commutation interrupt flag (COMIF).**

```c
void LL_TIM_ClearFlag_COM(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.COMIF]] (`SR` `COMIF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
