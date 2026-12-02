---
tags: [reference, function, ll, module-tim]
status: stub
gen: 9d4bbb9df726
---
# LL_TIM_SetOCRefClearInputSource

**Set the OCREF clear input source**

```c
void LL_TIM_SetOCRefClearInputSource(TIM_TypeDef *TIMx, uint32_t OCRefClearInputSource);
```

## Parameters
- `TIMx`: Timer instance
- `OCRefClearInputSource`: This parameter can be one of the following values: LL_TIM_OCREF_CLR_INT_NC LL_TIM_OCREF_CLR_INT_ETR

## Returns
None

## Notes from ST
- The OCxREF signal of a given channel can be cleared when a high level is applied on the OCREF_CLR_INPUT
- This function can only be used in Output compare and PWM modes.

## Registers it touches
- [[TIM1_SMCR.OCCS]] (`SMCR` `OCCS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
