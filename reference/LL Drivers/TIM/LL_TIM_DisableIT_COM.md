---
tags: [reference, function, ll, module-tim]
status: stub
gen: 1fa41c989929
---
# LL_TIM_DisableIT_COM

**Disable commutation interrupt (COMIE).**

```c
void LL_TIM_DisableIT_COM(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.COMIE]] (`DIER` `COMIE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
