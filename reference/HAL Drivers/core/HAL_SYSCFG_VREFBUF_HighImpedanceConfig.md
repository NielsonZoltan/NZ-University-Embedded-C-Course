---
tags: [reference, function, hal, module-core]
status: stub
gen: 04b63e4df133
---
# HAL_SYSCFG_VREFBUF_HighImpedanceConfig

**Configure the internal voltage reference buffer high impedance mode.**

```c
void HAL_SYSCFG_VREFBUF_HighImpedanceConfig(uint32_t Mode);
```

## Parameters
- `Mode`: specifies the high impedance mode This parameter can be one of the following values: SYSCFG_VREFBUF_HIGH_IMPEDANCE_DISABLE: VREF+ pin is internally connect to VREFINT output. SYSCFG_VREFBUF_HIGH_IMPEDANCE_ENABLE: VREF+ pin is high impedance.

## Returns
None

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
