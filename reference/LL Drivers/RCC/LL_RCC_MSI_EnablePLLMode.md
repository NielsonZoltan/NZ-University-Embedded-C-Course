---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 8f6cff52cb5d
---
# LL_RCC_MSI_EnablePLLMode

**Enable MSI PLL-mode (Hardware auto calibration with LSE)**

```c
void LL_RCC_MSI_EnablePLLMode(void);
```

## Returns
None

## Notes from ST
- MSIPLLEN must be enabled after LSE is enabled (LSEON enabled) and ready (LSERDY set by hardware)
- hardware protection to avoid enabling MSIPLLEN if LSE is not ready

## Registers it touches
- [[RCC_CR.MSIPLLEN]] (`CR` `MSIPLLEN`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
