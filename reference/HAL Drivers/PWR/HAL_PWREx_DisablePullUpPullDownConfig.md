---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 3188c27c9680
---
# HAL_PWREx_DisablePullUpPullDownConfig

**Disable pull-up and pull-down configuration.**

```c
void HAL_PWREx_DisablePullUpPullDownConfig(void);
```

## Returns
None

## Notes from ST
- When APC bit is cleared, the I/O pull-up and pull-down configurations defined in PWR_PUCRx and PWR_PDCRx registers are not applied in Standby and Shutdown modes.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
