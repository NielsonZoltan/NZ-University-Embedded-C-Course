---
tags: [reference, function, ll, module-tim]
status: stub
gen: 2c0ecd63e60b
---
# LL_TIM_DisableMasterSlaveMode

**Disable the Master/Slave mode.**

```c
void LL_TIM_DisableMasterSlaveMode(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- Macro IS_TIM_SLAVE_INSTANCE(TIMx) can be used to check whether or not a timer instance can operate as a slave timer.

## Registers it touches
- [[TIM1_SMCR.MSM]] (`SMCR` `MSM`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
