---
tags: [reference, function, hal, module-usart]
status: stub
gen: 2fa50b2e41d1
---
# HAL_USARTEx_ConfigNSS

**Configure the Slave Select input pin (NSS).**

```c
HAL_StatusTypeDef HAL_USARTEx_ConfigNSS(USART_HandleTypeDef *husart, uint32_t NSSConfig);
```

## Parameters
- `husart`: USART handle.
- `NSSConfig`: NSS configuration. This parameter can be one of the following values: USART_NSS_HARD USART_NSS_SOFT

## Returns
HAL status

## Notes from ST
- Software NSS management: SPI slave will always be selected and NSS input pin will be ignored.
- Hardware NSS management: the SPI slave selection depends on NSS input pin. The slave is selected when NSS is low and deselected when NSS is high.

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart_ex.c`
