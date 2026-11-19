---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: b8cd01c262db
---
# LL_LPUART_DisableIT_PE

**Disable Parity Error Interrupt**

```c
void LL_LPUART_DisableIT_PE(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.PEIE]] (`CR1` `PEIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
