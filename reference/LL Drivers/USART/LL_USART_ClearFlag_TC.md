---
tags: [reference, function, ll, module-usart]
status: stub
gen: 32a2292acf1c
---
# LL_USART_ClearFlag_TC

**Clear Transmission Complete Flag**

```c
void LL_USART_ClearFlag_TC(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_ICR.TCCF]] (`ICR` `TCCF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
