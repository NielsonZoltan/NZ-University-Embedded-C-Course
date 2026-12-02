---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: ca8bf63030ec
---
# LL_LPUART_DisableIT_TXE_TXFNF

**Disable TX Empty and TX FIFO Not Full Interrupt**

```c
void LL_LPUART_DisableIT_TXE_TXFNF(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `TXEIE_TXFNFIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
