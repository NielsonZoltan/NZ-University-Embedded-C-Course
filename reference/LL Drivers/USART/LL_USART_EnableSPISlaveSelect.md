---
tags: [reference, function, ll, module-usart]
status: stub
gen: 75949d849b14
---
# LL_USART_EnableSPISlaveSelect

**Enable SPI Slave Selection using NSS input pin**

```c
void LL_USART_EnableSPISlaveSelect(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_SPI_SLAVE_INSTANCE(USARTx) can be used to check whether or not SPI Slave mode feature is supported by the USARTx instance.
- SPI Slave Selection depends on NSS input pin (The slave is selected when NSS is low and deselected when NSS is high).

## Registers it touches
- [[USART1_CR2]] (`CR2` `DIS_NSS`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
