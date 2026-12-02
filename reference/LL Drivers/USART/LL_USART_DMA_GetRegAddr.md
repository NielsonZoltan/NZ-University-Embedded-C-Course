---
tags: [reference, function, ll, module-usart]
status: stub
gen: 8b0900bc425a
---
# LL_USART_DMA_GetRegAddr

**Get the data register address used for DMA transfer**

```c
uint32_t LL_USART_DMA_GetRegAddr(const USART_TypeDef *USARTx, uint32_t Direction);
```

## Parameters
- `USARTx`: USART Instance
- `Direction`: This parameter can be one of the following values: LL_USART_DMA_REG_DATA_TRANSMIT LL_USART_DMA_REG_DATA_RECEIVE

## Returns
Address of data register

## Registers it touches
- [[USART1_TDR.TDR]] (`TDR` `TDR`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
