---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: add7bb4eedee
---
# LL_LPUART_DisableIT_ERROR

**Disable Error Interrupt**

```c
void LL_LPUART_DisableIT_ERROR(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Notes from ST
- When set, Error Interrupt Enable Bit is enabling interrupt generation in case of a framing error, overrun error or noise flag (FE=1 or ORE=1 or NF=1 in the LPUARTx_ISR register). - 0: Interrupt is inhibited - 1: An interrupt is generated when FE=1 or ORE=1 or NF=1 in the LPUARTx_ISR register.

## Registers it touches
- [[LPUART1_CR3.EIE]] (`CR3` `EIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
