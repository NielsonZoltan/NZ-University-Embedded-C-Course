---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 377066aa2cb7
---
# LL_RCC_GetLPTIMClockFreq

**Return LPTIMx clock frequency**

```c
uint32_t LL_RCC_GetLPTIMClockFreq(uint32_t LPTIMxSource);
```

## Parameters
- `LPTIMxSource`: This parameter can be one of the following values: LL_RCC_LPTIM1_CLKSOURCE LL_RCC_LPTIM2_CLKSOURCE

## Returns
LPTIM clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator (HSI, LSI or LSE) is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
