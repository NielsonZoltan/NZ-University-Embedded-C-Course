---
tags: [reference, function, ll, module-usart]
status: stub
gen: 0565a0804c89
---
# LL_USART_SetDEAssertionTime

**Set DEAT (Driver Enable Assertion Time), Time value expressed on 5 bits ([4:0] bits).**

```c
void LL_USART_SetDEAssertionTime(USART_TypeDef *USARTx, uint32_t Time);
```

## Parameters
- `USARTx`: USART Instance
- `Time`: Value between Min_Data=0 and Max_Data=31

## Returns
None

## Notes from ST
- Macro IS_UART_DRIVER_ENABLE_INSTANCE(USARTx) can be used to check whether or not Driver Enable feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR1]] (`CR1` `DEAT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
