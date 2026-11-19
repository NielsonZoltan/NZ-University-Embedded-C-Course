---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 4b0e91d7c71a
---
# HAL_RCCEx_EnableLSECSS

**Enable the LSE Clock Security System.**

```c
void HAL_RCCEx_EnableLSECSS(void);
```

## Returns
None

## Notes from ST
- Prior to enable the LSE Clock Security System, LSE oscillator is to be enabled with HAL_RCC_OscConfig() and the LSE oscillator clock is to be selected as RTC clock with HAL_RCCEx_PeriphCLKConfig().

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
