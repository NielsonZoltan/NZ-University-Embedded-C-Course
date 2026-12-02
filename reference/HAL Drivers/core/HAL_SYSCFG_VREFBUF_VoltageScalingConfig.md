---
tags: [reference, function, hal, module-core]
status: stub
gen: c4466f4f1f80
---
# HAL_SYSCFG_VREFBUF_VoltageScalingConfig

**Configure the internal voltage reference buffer voltage scale.**

```c
void HAL_SYSCFG_VREFBUF_VoltageScalingConfig(uint32_t VoltageScaling);
```

## Parameters
- `VoltageScaling`: specifies the output voltage to achieve This parameter can be one of the following values: SYSCFG_VREFBUF_VOLTAGE_SCALE0: VREF_OUT1 around 2.048 V. This requires VDDA equal to or higher than 2.4 V. SYSCFG_VREFBUF_VOLTAGE_SCALE1: VREF_OUT2 around 2.5 V. This requires VDDA equal to or higher than 2.8 V.

## Returns
None

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
