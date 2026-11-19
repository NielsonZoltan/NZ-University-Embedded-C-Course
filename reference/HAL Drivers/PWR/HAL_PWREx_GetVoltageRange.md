---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 164addc543ef
---
# HAL_PWREx_GetVoltageRange

**Return Voltage Scaling Range.**

```c
uint32_t HAL_PWREx_GetVoltageRange(void);
```

## Returns
VOS bit field (PWR_REGULATOR_VOLTAGE_SCALE1 or PWR_REGULATOR_VOLTAGE_SCALE2 or PWR_REGULATOR_VOLTAGE_SCALE1_BOOST when applicable)

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
