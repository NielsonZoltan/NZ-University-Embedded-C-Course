---
tags: [reference, function, ll, module-tim]
status: stub
gen: e7d527d25c7e
---
# LL_TIM_IC_IsEnabledXORCombination

**Indicates whether the TIMx_CH1, CH2 and CH3 pins are connectected to the TI1 input.**

```c
uint32_t LL_TIM_IC_IsEnabledXORCombination(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_TIM_XOR_INSTANCE(TIMx) can be used to check whether or not a timer instance provides an XOR input.

## Registers it touches
- [[TIM1_CR2.TI1S]] (`CR2` `TI1S`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
