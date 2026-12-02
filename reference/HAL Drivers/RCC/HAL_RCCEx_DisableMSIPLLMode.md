---
tags: [reference, function, hal, module-rcc]
status: stub
gen: b2001022a811
---
# HAL_RCCEx_DisableMSIPLLMode

**Disable the PLL-mode of the MSI.**

```c
void HAL_RCCEx_DisableMSIPLLMode(void);
```

## Returns
None

## Notes from ST
- PLL-mode of the MSI is automatically reset when LSE oscillator is disabled.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
