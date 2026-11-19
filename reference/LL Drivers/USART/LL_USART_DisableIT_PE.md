---
tags: [reference, function, ll, module-usart]
status: stub
gen: 0e7711deddfa
---
# LL_USART_DisableIT_PE

**Disable Parity Error Interrupt**

```c
void LL_USART_DisableIT_PE(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR1.PEIE]] (`CR1` `PEIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
