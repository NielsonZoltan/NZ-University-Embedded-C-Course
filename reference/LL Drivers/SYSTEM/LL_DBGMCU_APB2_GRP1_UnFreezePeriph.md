---
tags: [reference, function, ll, module-system]
status: stub
gen: fca9bd64ed8d
---
# LL_DBGMCU_APB2_GRP1_UnFreezePeriph

**Unfreeze APB2 peripherals**

```c
void LL_DBGMCU_APB2_GRP1_UnFreezePeriph(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_DBGMCU_APB2_GRP1_TIM1_STOP LL_DBGMCU_APB2_GRP1_TIM8_STOP (*) LL_DBGMCU_APB2_GRP1_TIM15_STOP LL_DBGMCU_APB2_GRP1_TIM16_STOP LL_DBGMCU_APB2_GRP1_TIM17_STOP (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- `DBGMCU_APB2FZ` `DBG_TIMx_STOP`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
