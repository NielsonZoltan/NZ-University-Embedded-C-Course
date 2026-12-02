---
tags: [reference, function, ll, module-tim]
status: stub
gen: a36cb2b3eefd
---
# LL_TIM_SetRemap

**Remap TIM inputs (input channel, internal/external triggers).**

```c
void LL_TIM_SetRemap(TIM_TypeDef *TIMx, uint32_t Remap);
```

## Parameters
- `TIMx`: Timer instance
- `Remap`: Remap param depends on the TIMx. Description available only in CHM version of the User Manual (not in .pdf). Otherwise see Reference Manual description of OR registers. Below description summarizes "Timer Instance" and "Remap" param combinations:

## Returns
None

## Notes from ST
- Macro IS_TIM_REMAP_INSTANCE(TIMx) can be used to check whether or not a some timer inputs can be remapped.

## Registers it touches
- `TIM17_OR1` `TI1_RMP`

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
