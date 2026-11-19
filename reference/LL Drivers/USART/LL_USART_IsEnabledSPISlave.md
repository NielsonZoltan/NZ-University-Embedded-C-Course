---
tags: [reference, function, ll, module-usart]
status: stub
gen: 9275ca5d2a4d
---
# LL_USART_IsEnabledSPISlave

**Indicate if SPI Synchronous Slave mode is enabled**

```c
uint32_t LL_USART_IsEnabledSPISlave(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_UART_SPI_SLAVE_INSTANCE(USARTx) can be used to check whether or not SPI Slave mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2]] (`CR2` `SLVEN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
