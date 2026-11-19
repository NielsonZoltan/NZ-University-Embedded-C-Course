---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 3960078cdbc5
---
# HAL_PWR_EnterSLEEPMode

**Enter Sleep or Low-power Sleep mode.**

```c
void HAL_PWR_EnterSLEEPMode(uint32_t Regulator, uint8_t SLEEPEntry);
```

## Parameters
- `Regulator`: : Specifies the regulator state in Sleep/Low-power Sleep mode. This parameter can be one of the following values: PWR_MAINREGULATOR_ON Sleep mode (regulator in main mode) PWR_LOWPOWERREGULATOR_ON Low-power Sleep mode (regulator in low-power mode)
- `SLEEPEntry`: : Specifies if Sleep mode is entered with WFI or WFE instruction. This parameter can be one of the following values: PWR_SLEEPENTRY_WFI enter Sleep or Low-power Sleep mode with WFI instruction PWR_SLEEPENTRY_WFE enter Sleep or Low-power Sleep mode with WFE instruction

## Returns
None

## Notes from ST
- In Sleep/Low-power Sleep mode, all I/O pins keep the same state as in Run mode.
- Low-power Sleep mode is entered from Low-power Run mode. Therefore, if not yet in Low-power Run mode before calling HAL_PWR_EnterSLEEPMode() with Regulator set to PWR_LOWPOWERREGULATOR_ON, the user can optionally configure the Flash in power-down monde in setting the SLEEP_PD bit in FLASH_ACR register. Additionally, the clock frequency must be reduced below 2 MHz. Setting SLEEP_PD in FLASH_ACR then appropriately reducing the clock frequency must be done before calling HAL_PWR_EnterSLEEPMode() API.
- When exiting Low-power Sleep mode, the MCU is in Low-power Run mode. To move in Run mode, the user must resort to HAL_PWREx_DisableLowPowerRunMode() API.
- When WFI entry is used, tick interrupt have to be disabled if not desired as the interrupt wake up source.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
