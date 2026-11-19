---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 550d044c8dc4
---
# LL_LPUART_RequestEnterMuteMode

**Put LPUART in mute mode and set the RWU flag**

```c
void LL_LPUART_RequestEnterMuteMode(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_RQR.MMRQ]] (`RQR` `MMRQ`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
