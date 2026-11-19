---
tags: [reference, function, ll, module-usart]
status: stub
gen: 4840ddb8a7e3
---
# LL_USART_DisableClockInStopMode

**USART clock disabled in STOP Mode**

```c
void LL_USART_DisableClockInStopMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- When this function is called, USART Clock is disabled while in STOP mode

## Registers it touches
- [[USART1_CR3.UCESM]] (`CR3` `UCESM`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
