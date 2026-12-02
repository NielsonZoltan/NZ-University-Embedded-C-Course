---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 6dfabba2c633
---
# LL_LPUART_SetWakeUpMethod

**Set Receiver Wake Up method from Mute mode.**

```c
void LL_LPUART_SetWakeUpMethod(USART_TypeDef *LPUARTx, uint32_t Method);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Method`: This parameter can be one of the following values: LL_LPUART_WAKEUP_IDLELINE LL_LPUART_WAKEUP_ADDRESSMARK

## Returns
None

## Registers it touches
- [[LPUART1_CR1.WAKE]] (`CR1` `WAKE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
