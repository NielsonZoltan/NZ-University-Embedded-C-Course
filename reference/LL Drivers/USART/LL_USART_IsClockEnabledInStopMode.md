---
tags: [reference, function, ll, module-usart]
status: stub
gen: ec9113122bed
---
# LL_USART_IsClockEnabledInStopMode

**Indicate if USART clock is enabled in STOP Mode**

```c
uint32_t LL_USART_IsClockEnabledInStopMode(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR3.UCESM]] (`CR3` `UCESM`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
