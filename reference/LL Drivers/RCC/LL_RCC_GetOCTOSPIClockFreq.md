---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 426e59d0768e
---
# LL_RCC_GetOCTOSPIClockFreq

**Return OCTOSPI clock frequency**

```c
uint32_t LL_RCC_GetOCTOSPIClockFreq(uint32_t OCTOSPIxSource);
```

## Parameters
- `OCTOSPIxSource`: This parameter can be one of the following values: LL_RCC_OCTOSPI_CLKSOURCE

## Returns
OCTOSPI clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator PLLSAI is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
