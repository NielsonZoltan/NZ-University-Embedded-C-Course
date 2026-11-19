---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 086515c0560a
---
# LL_LPUART_TransmitData8

**Write in Transmitter Data Register (Transmit Data value, 8 bits)**

```c
void LL_LPUART_TransmitData8(USART_TypeDef *LPUARTx, uint8_t Value);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Value`: between Min_Data=0x00 and Max_Data=0xFF

## Returns
None

## Registers it touches
- [[LPUART1_TDR.TDR]] (`TDR` `TDR`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
