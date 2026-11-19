---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 39aed58cf98a
---
# LL_RCC_GetLTDCClockFreq

**Return LTDC clock frequency**

```c
uint32_t LL_RCC_GetLTDCClockFreq(uint32_t LTDCxSource);
```

## Parameters
- `LTDCxSource`: This parameter can be one of the following values: LL_RCC_LTDC_CLKSOURCE

## Returns
LTDC clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator PLLSAI is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
