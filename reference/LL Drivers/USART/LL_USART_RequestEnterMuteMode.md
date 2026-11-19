---
tags: [reference, function, ll, module-usart]
status: stub
gen: f6bde4574e8d
---
# LL_USART_RequestEnterMuteMode

**Put USART in mute mode and set the RWU flag**

```c
void LL_USART_RequestEnterMuteMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_RQR.MMRQ]] (`RQR` `MMRQ`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
