---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 8ec039b18227
---
# LL_LPUART_SetStopBitsLength

**Set the length of the stop bits**

```c
void LL_LPUART_SetStopBitsLength(USART_TypeDef *LPUARTx, uint32_t StopBits);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `StopBits`: This parameter can be one of the following values: LL_LPUART_STOPBITS_1 LL_LPUART_STOPBITS_2

## Returns
None

## Registers it touches
- [[LPUART1_CR2.STOP]] (`CR2` `STOP`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
