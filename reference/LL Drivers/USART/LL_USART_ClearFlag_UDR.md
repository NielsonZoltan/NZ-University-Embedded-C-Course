---
tags: [reference, function, ll, module-usart]
status: stub
gen: 7a9242dd31f8
---
# LL_USART_ClearFlag_UDR

**Clear SPI Slave Underrun Flag**

```c
void LL_USART_ClearFlag_UDR(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_SPI_SLAVE_INSTANCE(USARTx) can be used to check whether or not SPI Slave mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_ICR]] (`ICR` `UDRCF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
