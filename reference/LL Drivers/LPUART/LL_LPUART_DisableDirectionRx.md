---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 57f0d29110db
---
# LL_LPUART_DisableDirectionRx

**Receiver Disable**

```c
void LL_LPUART_DisableDirectionRx(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.RE]] (`CR1` `RE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
