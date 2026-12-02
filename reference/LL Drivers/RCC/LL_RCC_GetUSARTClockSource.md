---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f204f587d334
---
# LL_RCC_GetUSARTClockSource

**Get USARTx clock source**

```c
uint32_t LL_RCC_GetUSARTClockSource(uint32_t USARTx);
```

## Parameters
- `USARTx`: This parameter can be one of the following values: LL_RCC_USART1_CLKSOURCE LL_RCC_USART2_CLKSOURCE LL_RCC_USART3_CLKSOURCE (*) (*) value not defined in all devices.

## Returns
Returned value can be one of the following values: (*) value not defined in all devices.

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `USARTxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
