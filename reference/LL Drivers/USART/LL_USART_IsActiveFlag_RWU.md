---
tags: [reference, function, ll, module-usart]
status: stub
gen: c8309cdcb49d
---
# LL_USART_IsActiveFlag_RWU

**Check if the USART Receive Wake Up from mute mode Flag is set or not**

```c
uint32_t LL_USART_IsActiveFlag_RWU(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_ISR.RWU]] (`ISR` `RWU`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
