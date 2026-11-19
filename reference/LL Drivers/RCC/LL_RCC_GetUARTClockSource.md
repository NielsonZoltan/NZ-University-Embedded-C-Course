---
tags: [reference, function, ll, module-rcc]
status: stub
gen: e864cefeed02
---
# LL_RCC_GetUARTClockSource

**Get UARTx clock source**

```c
uint32_t LL_RCC_GetUARTClockSource(uint32_t UARTx);
```

## Parameters
- `UARTx`: This parameter can be one of the following values: LL_RCC_UART4_CLKSOURCE LL_RCC_UART5_CLKSOURCE

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `UARTxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
