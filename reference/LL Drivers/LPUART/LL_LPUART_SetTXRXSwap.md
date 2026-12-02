---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: d35a6dc45c0b
---
# LL_LPUART_SetTXRXSwap

**Configure TX/RX pins swapping setting.**

```c
void LL_LPUART_SetTXRXSwap(USART_TypeDef *LPUARTx, uint32_t SwapConfig);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `SwapConfig`: This parameter can be one of the following values: LL_LPUART_TXRX_STANDARD LL_LPUART_TXRX_SWAPPED

## Returns
None

## Registers it touches
- [[LPUART1_CR2.SWAP]] (`CR2` `SWAP`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
