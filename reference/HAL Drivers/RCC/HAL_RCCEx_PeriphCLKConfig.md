---
tags: [reference, function, hal, module-rcc]
status: stub
gen: ce757028fcf1
---
# HAL_RCCEx_PeriphCLKConfig

**Initialize the RCC extended peripherals clocks according to the specified parameters in the RCC_PeriphCLKInitTypeDef.**

```c
HAL_StatusTypeDef HAL_RCCEx_PeriphCLKConfig(RCC_PeriphCLKInitTypeDef *PeriphClkInit);
```

## Parameters
- `PeriphClkInit`: pointer to an RCC_PeriphCLKInitTypeDef structure that contains a field PeriphClockSelection which can be a combination of the following values: RCC_PERIPHCLK_RTC RTC peripheral clock RCC_PERIPHCLK_ADC ADC peripheral clock

## Returns
HAL status

## Notes from ST
- Care must be taken when HAL_RCCEx_PeriphCLKConfig() is used to select the RTC clock source: in this case the access to Backup domain is enabled.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
