---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 0afc7d167af6
---
# HAL_RCCEx_StandbyMSIRangeConfig

**Configure the MSI range after standby mode.**

```c
void HAL_RCCEx_StandbyMSIRangeConfig(uint32_t MSIRange);
```

## Parameters
- `MSIRange`: MSI range This parameter can be one of the following values: RCC_MSIRANGE_4 Range 4 around 1 MHz RCC_MSIRANGE_5 Range 5 around 2 MHz RCC_MSIRANGE_6 Range 6 around 4 MHz (reset value) RCC_MSIRANGE_7 Range 7 around 8 MHz

## Returns
None

## Notes from ST
- After Standby its frequency can be selected between 4 possible values (1, 2, 4 or 8 MHz).

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
