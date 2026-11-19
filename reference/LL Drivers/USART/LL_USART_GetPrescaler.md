---
tags: [reference, function, ll, module-usart]
status: stub
gen: 64aff2df38a1
---
# LL_USART_GetPrescaler

**Retrieve the Clock source prescaler for baudrate generator and oversampling**

```c
uint32_t LL_USART_GetPrescaler(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- `PRESC` `PRESCALER`

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
