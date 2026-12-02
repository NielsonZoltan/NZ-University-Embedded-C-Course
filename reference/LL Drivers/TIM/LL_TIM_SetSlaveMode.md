---
tags: [reference, function, ll, module-tim]
status: stub
gen: 6370f0a8c766
---
# LL_TIM_SetSlaveMode

**Set the synchronization mode of a slave timer.**

```c
void LL_TIM_SetSlaveMode(TIM_TypeDef *TIMx, uint32_t SlaveMode);
```

## Parameters
- `TIMx`: Timer instance
- `SlaveMode`: This parameter can be one of the following values: LL_TIM_SLAVEMODE_DISABLED LL_TIM_SLAVEMODE_RESET LL_TIM_SLAVEMODE_GATED LL_TIM_SLAVEMODE_TRIGGER LL_TIM_SLAVEMODE_COMBINED_RESETTRIGGER

## Returns
None

## Notes from ST
- Macro IS_TIM_SLAVE_INSTANCE(TIMx) can be used to check whether or not a timer instance can operate as a slave timer.

## Registers it touches
- [[TIM1_SMCR.SMS]] (`SMCR` `SMS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
