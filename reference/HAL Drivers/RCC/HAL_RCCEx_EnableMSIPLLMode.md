---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 7ef164bcd44b
---
# HAL_RCCEx_EnableMSIPLLMode

**Enable the PLL-mode of the MSI.**

```c
void HAL_RCCEx_EnableMSIPLLMode(void);
```

## Returns
None

## Notes from ST
- Prior to enable the PLL-mode of the MSI for automatic hardware calibration LSE oscillator is to be enabled with HAL_RCC_OscConfig().

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
