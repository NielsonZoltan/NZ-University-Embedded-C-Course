---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 11c83c1429f6
---
# LL_RCC_GetDSIClockFreq

**Return DSI clock frequency**

```c
uint32_t LL_RCC_GetDSIClockFreq(uint32_t DSIxSource);
```

## Parameters
- `DSIxSource`: This parameter can be one of the following values: LL_RCC_DSI_CLKSOURCE

## Returns
DSI clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator is not ready - @ref LL_RCC_PERIPH_FREQUENCY_NA indicates that external clock is used

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
