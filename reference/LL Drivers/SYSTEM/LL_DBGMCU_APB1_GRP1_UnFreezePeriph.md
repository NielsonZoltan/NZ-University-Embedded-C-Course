---
tags: [reference, function, ll, module-system]
status: stub
gen: 40e58a211aed
---
# LL_DBGMCU_APB1_GRP1_UnFreezePeriph

**Unfreeze APB1 peripherals (group1 peripherals)**

```c
void LL_DBGMCU_APB1_GRP1_UnFreezePeriph(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_DBGMCU_APB1_GRP1_TIM2_STOP LL_DBGMCU_APB1_GRP1_TIM3_STOP (*) LL_DBGMCU_APB1_GRP1_TIM4_STOP (*) LL_DBGMCU_APB1_GRP1_TIM5_STOP (*) LL_DBGMCU_APB1_GRP1_TIM6_STOP LL_DBGMCU_APB1_GRP1_TIM7_STOP (*) LL_DBGMCU_APB1_GRP1_RTC_STOP LL_DBGMCU_APB1_GRP1_WWDG_STOP LL_DBGMCU_APB1_GRP1_IWDG_STOP LL_DBGMCU_APB1_GRP1_I2C1_STOP LL_DBGMCU_APB1_GRP1_I2C2_STOP (*) LL_DBGMCU_APB1_GRP1_I2C3_STOP LL_DBGMCU_APB1_GRP1_CAN_STOP LL_DBGMCU_APB1_GRP1_CAN2_STOP (*) LL_DBGMCU_APB1_GRP1_LPTIM1_STOP (*) value not defined in all devices.

## Returns
None

## Registers it touches
- `DBGMCU_APB1FZR1` `DBG_xxxx_STOP`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
