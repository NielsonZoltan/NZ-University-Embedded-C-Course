---
tags: [reference, function, ll, module-usart]
status: stub
gen: 19cf4e2b6b7b
---
# LL_USART_EnableIT_CM

**Enable Character Match Interrupt**

```c
void LL_USART_EnableIT_CM(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR1.CMIE]] (`CR1` `CMIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
