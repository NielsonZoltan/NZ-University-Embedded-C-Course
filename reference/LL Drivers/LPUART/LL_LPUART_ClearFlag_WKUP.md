---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 28b36fdec169
---
# LL_LPUART_ClearFlag_WKUP

**Clear Wake Up from stop mode Flag**

```c
void LL_LPUART_ClearFlag_WKUP(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_ICR.WUCF]] (`ICR` `WUCF`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
