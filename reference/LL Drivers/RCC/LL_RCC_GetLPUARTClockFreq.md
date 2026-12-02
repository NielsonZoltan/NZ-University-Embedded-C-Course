---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 97c7440a8b5d
---
# LL_RCC_GetLPUARTClockFreq

**Return LPUARTx clock frequency**

```c
uint32_t LL_RCC_GetLPUARTClockFreq(uint32_t LPUARTxSource);
```

## Parameters
- `LPUARTxSource`: This parameter can be one of the following values: LL_RCC_LPUART1_CLKSOURCE

## Returns
LPUART clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator (HSI or LSE) is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
