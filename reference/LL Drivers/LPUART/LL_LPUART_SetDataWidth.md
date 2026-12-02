---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 88b12c0b2e85
---
# LL_LPUART_SetDataWidth

**Set Word length (nb of data bits, excluding start and stop bits)**

```c
void LL_LPUART_SetDataWidth(USART_TypeDef *LPUARTx, uint32_t DataWidth);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `DataWidth`: This parameter can be one of the following values: LL_LPUART_DATAWIDTH_7B LL_LPUART_DATAWIDTH_8B LL_LPUART_DATAWIDTH_9B

## Returns
None

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `M`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
