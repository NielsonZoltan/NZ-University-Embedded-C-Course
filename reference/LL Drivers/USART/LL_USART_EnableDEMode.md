---
tags: [reference, function, ll, module-usart]
status: stub
gen: 5c9a0a73d0c7
---
# LL_USART_EnableDEMode

**Enable Driver Enable (DE) Mode**

```c
void LL_USART_EnableDEMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_DRIVER_ENABLE_INSTANCE(USARTx) can be used to check whether or not Driver Enable feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.DEM]] (`CR3` `DEM`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
