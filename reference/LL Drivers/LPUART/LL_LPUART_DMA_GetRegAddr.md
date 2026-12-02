---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: de4d06f635b6
---
# LL_LPUART_DMA_GetRegAddr

**Get the LPUART data register address used for DMA transfer**

```c
uint32_t LL_LPUART_DMA_GetRegAddr(const USART_TypeDef *LPUARTx, uint32_t Direction);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Direction`: This parameter can be one of the following values: LL_LPUART_DMA_REG_DATA_TRANSMIT LL_LPUART_DMA_REG_DATA_RECEIVE

## Returns
Address of data register

## Registers it touches
- [[LPUART1_TDR.TDR]] (`TDR` `TDR`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
