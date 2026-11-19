---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 24646af37f8f
---
# LL_LPUART_DisableDMADeactOnRxErr

**Disable DMA Disabling on Reception Error**

```c
void LL_LPUART_DisableDMADeactOnRxErr(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3.DDRE]] (`CR3` `DDRE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
