---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 927ef194f600
---
# HAL_PWREx_EnableLowPowerRunMode

**Enter Low-power Run mode**

```c
void HAL_PWREx_EnableLowPowerRunMode(void);
```

## Returns
None

## Notes from ST
- In Low-power Run mode, all I/O pins keep the same state as in Run mode.
- When Regulator is set to PWR_LOWPOWERREGULATOR_ON, the user can optionally configure the Flash in power-down monde in setting the RUN_PD bit in FLASH_ACR register. Additionally, the clock frequency must be reduced below 2 MHz. Setting RUN_PD in FLASH_ACR then appropriately reducing the clock frequency must be done before calling HAL_PWREx_EnableLowPowerRunMode() API.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
