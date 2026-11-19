---
tags: [reference, function, ll, module-tim]
status: stub
gen: 73441a3d668c
---
# LL_TIM_CC_SetLockLevel

**Set the lock level to freeze the configuration of several capture/compare parameters.**

```c
void LL_TIM_CC_SetLockLevel(TIM_TypeDef *TIMx, uint32_t LockLevel);
```

## Parameters
- `TIMx`: Timer instance
- `LockLevel`: This parameter can be one of the following values: LL_TIM_LOCKLEVEL_OFF LL_TIM_LOCKLEVEL_1 LL_TIM_LOCKLEVEL_2 LL_TIM_LOCKLEVEL_3

## Returns
None

## Notes from ST
- Macro IS_TIM_BREAK_INSTANCE(TIMx) can be used to check whether or not the lock mechanism is supported by a timer instance.

## Registers it touches
- [[TIM1_BDTR.LOCK]] (`BDTR` `LOCK`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
