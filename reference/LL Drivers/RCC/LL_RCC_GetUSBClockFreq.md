---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 98da7db19b0a
---
# LL_RCC_GetUSBClockFreq

**Return USBx clock frequency**

```c
uint32_t LL_RCC_GetUSBClockFreq(uint32_t USBxSource);
```

## Parameters
- `USBxSource`: This parameter can be one of the following values: LL_RCC_USB_CLKSOURCE

## Returns
USB clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator (MSI) or PLL is not ready - @ref LL_RCC_PERIPH_FREQUENCY_NA indicates that no clock source selected

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
