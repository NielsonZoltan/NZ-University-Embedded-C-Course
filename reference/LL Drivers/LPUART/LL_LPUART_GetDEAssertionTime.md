---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 352f5c171382
---
# LL_LPUART_GetDEAssertionTime

**Return DEAT (Driver Enable Assertion Time)**

```c
uint32_t LL_LPUART_GetDEAssertionTime(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Time value expressed on 5 bits ([4:0] bits) : Time Value between Min_Data=0 and Max_Data=31

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `DEAT`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
