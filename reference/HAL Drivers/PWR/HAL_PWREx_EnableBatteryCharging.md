---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 6bbb7fb087fa
---
# HAL_PWREx_EnableBatteryCharging

**Enable battery charging. When VDD is present, charge the external battery on VBAT through an internal resistor.**

```c
void HAL_PWREx_EnableBatteryCharging(uint32_t ResistorSelection);
```

## Parameters
- `ResistorSelection`: specifies the resistor impedance. This parameter can be one of the following values: PWR_BATTERY_CHARGING_RESISTOR_5 5 kOhms resistor PWR_BATTERY_CHARGING_RESISTOR_1_5 1.5 kOhms resistor

## Returns
None

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
