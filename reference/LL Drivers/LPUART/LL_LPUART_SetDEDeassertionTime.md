---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: f76e93bd5910
---
# LL_LPUART_SetDEDeassertionTime

**Set DEDT (Driver Enable De-Assertion Time), Time value expressed on 5 bits ([4:0] bits).**

```c
void LL_LPUART_SetDEDeassertionTime(USART_TypeDef *LPUARTx, uint32_t Time);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Time`: Value between Min_Data=0 and Max_Data=31

## Returns
None

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `DEDT`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
