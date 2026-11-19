---
tags: [reference, function, ll, module-system]
status: stub
gen: aeeb3dab3777
---
# LL_DBGMCU_APB1_GRP2_UnFreezePeriph

**Unfreeze APB1 peripherals (group2 peripherals)**

```c
void LL_DBGMCU_APB1_GRP2_UnFreezePeriph(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_DBGMCU_APB1_GRP2_I2C4_STOP (*) LL_DBGMCU_APB1_GRP2_LPTIM2_STOP (*) value not defined in all devices.

## Returns
None

## Registers it touches
- `DBGMCU_APB1FZR2` `DBG_xxxx_STOP`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
