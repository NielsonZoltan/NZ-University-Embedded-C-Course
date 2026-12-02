---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 36a3771a1542
---
# HAL_RCCEx_WakeUpStopCLKConfig

**Configure the oscillator clock source for wakeup from Stop and CSS backup clock.**

```c
void HAL_RCCEx_WakeUpStopCLKConfig(uint32_t WakeUpClk);
```

## Parameters
- `WakeUpClk`: Wakeup clock This parameter can be one of the following values: RCC_STOP_WAKEUPCLOCK_MSI MSI oscillator selection RCC_STOP_WAKEUPCLOCK_HSI HSI oscillator selection

## Returns
None

## Notes from ST
- This function shall not be called after the Clock Security System on HSE has been enabled.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
