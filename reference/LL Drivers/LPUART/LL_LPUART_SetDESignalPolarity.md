---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 565ca842ef1c
---
# LL_LPUART_SetDESignalPolarity

**Select Driver Enable Polarity**

```c
void LL_LPUART_SetDESignalPolarity(USART_TypeDef *LPUARTx, uint32_t Polarity);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Polarity`: This parameter can be one of the following values: LL_LPUART_DE_POLARITY_HIGH LL_LPUART_DE_POLARITY_LOW

## Returns
None

## Registers it touches
- [[LPUART1_CR3.DEP]] (`CR3` `DEP`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
