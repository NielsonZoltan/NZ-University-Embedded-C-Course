---
tags: [reference, function, ll, module-usart]
status: stub
gen: fb960a136953
---
# LL_USART_SetDESignalPolarity

**Select Driver Enable Polarity**

```c
void LL_USART_SetDESignalPolarity(USART_TypeDef *USARTx, uint32_t Polarity);
```

## Parameters
- `USARTx`: USART Instance
- `Polarity`: This parameter can be one of the following values: LL_USART_DE_POLARITY_HIGH LL_USART_DE_POLARITY_LOW

## Returns
None

## Notes from ST
- Macro IS_UART_DRIVER_ENABLE_INSTANCE(USARTx) can be used to check whether or not Driver Enable feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.DEP]] (`CR3` `DEP`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
