---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 27b00f90c30c
---
# LL_RCC_GetDFSDMAudioClockFreq

**Return DFSDMx Audio clock frequency**

```c
uint32_t LL_RCC_GetDFSDMAudioClockFreq(uint32_t DFSDMxSource);
```

## Parameters
- `DFSDMxSource`: This parameter can be one of the following values: LL_RCC_DFSDM1_AUDIO_CLKSOURCE

## Returns
DFSDM clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
