---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 5856220c2e06
---
# LL_RCC_SetLPUARTClockSource

**Configure LPUART1x clock source**

```c
void LL_RCC_SetLPUARTClockSource(uint32_t LPUARTxSource);
```

## Parameters
- `LPUARTxSource`: This parameter can be one of the following values: LL_RCC_LPUART1_CLKSOURCE_PCLK1 LL_RCC_LPUART1_CLKSOURCE_SYSCLK LL_RCC_LPUART1_CLKSOURCE_HSI LL_RCC_LPUART1_CLKSOURCE_LSE

## Returns
None

## Registers it touches
- [[RCC_CCIPR.LPUART1SEL]] (`CCIPR` `LPUART1SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
