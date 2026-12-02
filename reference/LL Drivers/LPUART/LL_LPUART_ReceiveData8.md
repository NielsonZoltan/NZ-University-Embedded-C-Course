---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 8ec12ad458e9
---
# LL_LPUART_ReceiveData8

**Read Receiver Data register (Receive Data value, 8 bits)**

```c
uint8_t LL_LPUART_ReceiveData8(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Time Value between Min_Data=0x00 and Max_Data=0xFF

## Registers it touches
- [[LPUART1_RDR.RDR]] (`RDR` `RDR`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
