---
tags: [reference, function, ll, module-usart]
status: stub
gen: cf6488de95b5
---
# LL_USART_SetTXRXSwap

**Configure TX/RX pins swapping setting.**

```c
void LL_USART_SetTXRXSwap(USART_TypeDef *USARTx, uint32_t SwapConfig);
```

## Parameters
- `USARTx`: USART Instance
- `SwapConfig`: This parameter can be one of the following values: LL_USART_TXRX_STANDARD LL_USART_TXRX_SWAPPED

## Returns
None

## Registers it touches
- [[USART1_CR2.SWAP]] (`CR2` `SWAP`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
