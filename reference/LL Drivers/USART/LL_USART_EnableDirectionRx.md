---
tags: [reference, function, ll, module-usart]
status: stub
gen: 880ad8f8ef18
---
# LL_USART_EnableDirectionRx

**Receiver Enable (Receiver is enabled and begins searching for a start bit)**

```c
void LL_USART_EnableDirectionRx(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR1.RE]] (`CR1` `RE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
