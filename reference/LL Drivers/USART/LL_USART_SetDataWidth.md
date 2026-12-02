---
tags: [reference, function, ll, module-usart]
status: stub
gen: 746bb43ff933
---
# LL_USART_SetDataWidth

**Set Word length (i.e. nb of data bits, excluding start and stop bits)**

```c
void LL_USART_SetDataWidth(USART_TypeDef *USARTx, uint32_t DataWidth);
```

## Parameters
- `USARTx`: USART Instance
- `DataWidth`: This parameter can be one of the following values: LL_USART_DATAWIDTH_7B LL_USART_DATAWIDTH_8B LL_USART_DATAWIDTH_9B

## Returns
None

## Registers it touches
- [[USART1_CR1.M1]] (`CR1` `M1`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
