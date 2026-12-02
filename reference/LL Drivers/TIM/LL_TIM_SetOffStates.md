---
tags: [reference, function, ll, module-tim]
status: stub
gen: 165db8d8b642
---
# LL_TIM_SetOffStates

**Select the outputs off state (enabled v.s. disabled) in Idle and Run modes.**

```c
void LL_TIM_SetOffStates(TIM_TypeDef *TIMx, uint32_t OffStateIdle, uint32_t OffStateRun);
```

## Parameters
- `TIMx`: Timer instance
- `OffStateIdle`: This parameter can be one of the following values: LL_TIM_OSSI_DISABLE LL_TIM_OSSI_ENABLE
- `OffStateRun`: This parameter can be one of the following values: LL_TIM_OSSR_DISABLE LL_TIM_OSSR_ENABLE

## Returns
None

## Notes from ST
- Macro IS_TIM_BREAK_INSTANCE(TIMx) can be used to check whether or not a timer instance provides a break input.

## Registers it touches
- [[TIM1_BDTR.OSSR]] (`BDTR` `OSSR`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
