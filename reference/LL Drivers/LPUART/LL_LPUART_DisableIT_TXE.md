---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: be1c2fa46f70
---
# LL_LPUART_DisableIT_TXE

**Disable TX Empty Interrupt**

```c
void LL_LPUART_DisableIT_TXE(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.TXEIE]] (`CR1` `TXEIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
