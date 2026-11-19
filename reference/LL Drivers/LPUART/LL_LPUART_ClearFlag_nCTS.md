---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 76d2ec78a1c4
---
# LL_LPUART_ClearFlag_nCTS

**Clear CTS Interrupt Flag**

```c
void LL_LPUART_ClearFlag_nCTS(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_ICR.CTSCF]] (`ICR` `CTSCF`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
