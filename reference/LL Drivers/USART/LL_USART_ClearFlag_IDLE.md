---
tags: [reference, function, ll, module-usart]
status: stub
gen: e9c7ae463b0b
---
# LL_USART_ClearFlag_IDLE

**Clear IDLE line detected Flag**

```c
void LL_USART_ClearFlag_IDLE(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_ICR.IDLECF]] (`ICR` `IDLECF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
