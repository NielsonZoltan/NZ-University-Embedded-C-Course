---
tags: [reference, function, ll, module-rcc]
status: stub
gen: dc2419e51273
---
# LL_RCC_SetUSARTClockSource

**Configure USARTx clock source**

```c
void LL_RCC_SetUSARTClockSource(uint32_t USARTxSource);
```

## Parameters
- `USARTxSource`: This parameter can be one of the following values: LL_RCC_USART1_CLKSOURCE_PCLK2 LL_RCC_USART1_CLKSOURCE_SYSCLK LL_RCC_USART1_CLKSOURCE_HSI LL_RCC_USART1_CLKSOURCE_LSE LL_RCC_USART2_CLKSOURCE_PCLK1 LL_RCC_USART2_CLKSOURCE_SYSCLK LL_RCC_USART2_CLKSOURCE_HSI LL_RCC_USART2_CLKSOURCE_LSE LL_RCC_USART3_CLKSOURCE_PCLK1 (*) LL_RCC_USART3_CLKSOURCE_SYSCLK (*) LL_RCC_USART3_CLKSOURCE_HSI (*) LL_RCC_USART3_CLKSOURCE_LSE (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `USARTxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
