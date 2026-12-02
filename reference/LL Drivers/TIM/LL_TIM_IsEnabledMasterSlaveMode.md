---
tags: [reference, function, ll, module-tim]
status: stub
gen: 52ee764d2fd1
---
# LL_TIM_IsEnabledMasterSlaveMode

**Indicates whether the Master/Slave mode is enabled.**

```c
uint32_t LL_TIM_IsEnabledMasterSlaveMode(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_TIM_SLAVE_INSTANCE(TIMx) can be used to check whether or not a timer instance can operate as a slave timer.

## Registers it touches
- [[TIM1_SMCR.MSM]] (`SMCR` `MSM`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
