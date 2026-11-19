---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 40b78d7a1904
---
# LL_RCC_GetUSARTClockFreq

**Return USARTx clock frequency**

```c
uint32_t LL_RCC_GetUSARTClockFreq(uint32_t USARTxSource);
```

## Parameters
- `USARTxSource`: This parameter can be one of the following values: LL_RCC_USART1_CLKSOURCE LL_RCC_USART2_CLKSOURCE LL_RCC_USART3_CLKSOURCE (*) (*) value not defined in all devices.

## Returns
USART clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator (HSI or LSE) is not ready

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
