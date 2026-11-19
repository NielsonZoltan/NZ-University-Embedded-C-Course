---
tags: [reference, function, ll, module-usart]
status: stub
gen: b1f5ca459063
---
# LL_USART_DisableDirectionRx

**Receiver Disable**

```c
void LL_USART_DisableDirectionRx(USART_TypeDef *USARTx);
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
