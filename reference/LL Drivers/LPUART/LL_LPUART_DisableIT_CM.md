---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: b077cc6fe768
---
# LL_LPUART_DisableIT_CM

**Disable Character Match Interrupt**

```c
void LL_LPUART_DisableIT_CM(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.CMIE]] (`CR1` `CMIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
