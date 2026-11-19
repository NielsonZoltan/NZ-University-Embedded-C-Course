---
tags: [reference, function, ll, module-tim]
status: stub
gen: e2d63a1152fb
---
# LL_TIM_IC_DisableXORCombination

**Disconnect the TIMx_CH1, CH2 and CH3 pins from the TI1 input.**

```c
void LL_TIM_IC_DisableXORCombination(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- Macro IS_TIM_XOR_INSTANCE(TIMx) can be used to check whether or not a timer instance provides an XOR input.

## Registers it touches
- [[TIM1_CR2.TI1S]] (`CR2` `TI1S`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
