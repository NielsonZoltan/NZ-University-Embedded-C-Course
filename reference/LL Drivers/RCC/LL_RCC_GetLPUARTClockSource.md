---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 81cb8a2c07aa
---
# LL_RCC_GetLPUARTClockSource

**Get LPUARTx clock source**

```c
uint32_t LL_RCC_GetLPUARTClockSource(uint32_t LPUARTx);
```

## Parameters
- `LPUARTx`: This parameter can be one of the following values: LL_RCC_LPUART1_CLKSOURCE

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RCC_CCIPR.LPUART1SEL]] (`CCIPR` `LPUART1SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
