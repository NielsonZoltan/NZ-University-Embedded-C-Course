---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c32551ddc8c5
---
# LL_RCC_GetSWPMIClockFreq

**Return SWPMIx clock frequency**

```c
uint32_t LL_RCC_GetSWPMIClockFreq(uint32_t SWPMIxSource);
```

## Parameters
- `SWPMIxSource`: This parameter can be one of the following values: LL_RCC_SWPMI1_CLKSOURCE

## Returns
SWPMI clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator (HSI) is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
