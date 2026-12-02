---
tags: [reference, function, ll, module-usart]
status: stub
gen: 1fe99b026066
---
# LL_USART_EnableClockInStopMode

**USART Clock enabled in STOP Mode**

```c
void LL_USART_EnableClockInStopMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- When this function is called, USART Clock is enabled while in STOP mode

## Registers it touches
- [[USART1_CR3.UCESM]] (`CR3` `UCESM`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
