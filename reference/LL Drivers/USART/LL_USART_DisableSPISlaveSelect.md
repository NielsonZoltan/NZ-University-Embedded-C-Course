---
tags: [reference, function, ll, module-usart]
status: stub
gen: 8bf632860bfa
---
# LL_USART_DisableSPISlaveSelect

**Disable SPI Slave Selection using NSS input pin**

```c
void LL_USART_DisableSPISlaveSelect(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_SPI_SLAVE_INSTANCE(USARTx) can be used to check whether or not SPI Slave mode feature is supported by the USARTx instance.
- SPI Slave will be always selected and NSS input pin will be ignored.

## Registers it touches
- [[USART1_CR2]] (`CR2` `DIS_NSS`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
