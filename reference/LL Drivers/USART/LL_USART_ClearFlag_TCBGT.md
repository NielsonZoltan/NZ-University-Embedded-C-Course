---
tags: [reference, function, ll, module-usart]
status: stub
gen: 75174f5484f5
---
# LL_USART_ClearFlag_TCBGT

**Clear Smartcard Transmission Complete Before Guard Time Flag**

```c
void LL_USART_ClearFlag_TCBGT(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_ICR]] (`ICR` `TCBGTCF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
