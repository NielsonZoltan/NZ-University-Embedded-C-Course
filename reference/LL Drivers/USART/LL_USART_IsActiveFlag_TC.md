---
tags: [reference, function, ll, module-usart]
status: stub
gen: bb553af126a1
---
# LL_USART_IsActiveFlag_TC

**Check if the USART Transmission Complete Flag is set or not**

```c
uint32_t LL_USART_IsActiveFlag_TC(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_ISR.TC]] (`ISR` `TC`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
