---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 452055826af7
---
# LL_RCC_GetUARTClockFreq

**Return UARTx clock frequency**

```c
uint32_t LL_RCC_GetUARTClockFreq(uint32_t UARTxSource);
```

## Parameters
- `UARTxSource`: This parameter can be one of the following values: LL_RCC_UART4_CLKSOURCE LL_RCC_UART5_CLKSOURCE

## Returns
UART clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator (HSI or LSE) is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
