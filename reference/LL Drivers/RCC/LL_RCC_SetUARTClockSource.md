---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 0cdbcb365fe7
---
# LL_RCC_SetUARTClockSource

**Configure UARTx clock source**

```c
void LL_RCC_SetUARTClockSource(uint32_t UARTxSource);
```

## Parameters
- `UARTxSource`: This parameter can be one of the following values: LL_RCC_UART4_CLKSOURCE_PCLK1 LL_RCC_UART4_CLKSOURCE_SYSCLK LL_RCC_UART4_CLKSOURCE_HSI LL_RCC_UART4_CLKSOURCE_LSE LL_RCC_UART5_CLKSOURCE_PCLK1 LL_RCC_UART5_CLKSOURCE_SYSCLK LL_RCC_UART5_CLKSOURCE_HSI LL_RCC_UART5_CLKSOURCE_LSE

## Returns
None

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `UARTxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
