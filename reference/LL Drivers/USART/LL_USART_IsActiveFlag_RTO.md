---
tags: [reference, function, ll, module-usart]
status: stub
gen: 5bff6e2e768e
---
# LL_USART_IsActiveFlag_RTO

**Check if the USART Receiver Time Out Flag is set or not**

```c
uint32_t LL_USART_IsActiveFlag_RTO(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_ISR.RTOF]] (`ISR` `RTOF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
