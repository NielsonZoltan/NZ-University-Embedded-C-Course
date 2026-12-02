---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: d0f871d658e9
---
# LL_LPUART_SetTXPinLevel

**Configure TX pin active level logic**

```c
void LL_LPUART_SetTXPinLevel(USART_TypeDef *LPUARTx, uint32_t PinInvMethod);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `PinInvMethod`: This parameter can be one of the following values: LL_LPUART_TXPIN_LEVEL_STANDARD LL_LPUART_TXPIN_LEVEL_INVERTED

## Returns
None

## Registers it touches
- [[LPUART1_CR2.TXINV]] (`CR2` `TXINV`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
