---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 21ce055f46fa
---
# LL_LPUART_SetBinaryDataLogic

**Configure Binary data logic.**

```c
void LL_LPUART_SetBinaryDataLogic(USART_TypeDef *LPUARTx, uint32_t DataLogic);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `DataLogic`: This parameter can be one of the following values: LL_LPUART_BINARY_LOGIC_POSITIVE LL_LPUART_BINARY_LOGIC_NEGATIVE

## Returns
None

## Notes from ST
- Allow to define how Logical data from the data register are send/received : either in positive/direct logic (1=H, 0=L) or in negative/inverse logic (1=L, 0=H)

## Registers it touches
- [[LPUART1_CR2]] (`CR2` `DATAINV`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
