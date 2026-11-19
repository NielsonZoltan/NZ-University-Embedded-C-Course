---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 7afaad0ed85f
---
# LL_LPUART_SetWKUPType

**Select event type for Wake UP Interrupt Flag (WUS[1:0] bits)**

```c
void LL_LPUART_SetWKUPType(USART_TypeDef *LPUARTx, uint32_t Type);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Type`: This parameter can be one of the following values: LL_LPUART_WAKEUP_ON_ADDRESS LL_LPUART_WAKEUP_ON_STARTBIT LL_LPUART_WAKEUP_ON_RXNE

## Returns
None

## Registers it touches
- [[LPUART1_CR3.WUS]] (`CR3` `WUS`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
