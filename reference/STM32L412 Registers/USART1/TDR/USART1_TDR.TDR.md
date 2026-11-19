---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 821df10bdf14
---
# USART1_TDR.TDR

**Transmit data value**

| | |
|---|---|
| Register | [[USART1_TDR]] |
| Bits | `[8:0]` (9 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_TDR_TDR`, `USART_TDR_TDR_Msk`, `USART_TDR_TDR_Pos` |

## In C
```c
uint32_t v = (USART1->TDR & USART_TDR_TDR_Msk) >> USART_TDR_TDR_Pos;  // read
USART1->TDR = (USART1->TDR & ~USART_TDR_TDR_Msk) | (new_value << USART_TDR_TDR_Pos);  // write
```

## Driver functions that use it
[[LL_USART_DMA_GetRegAddr]], [[LL_USART_TransmitData8]], [[LL_USART_TransmitData9]]

## Related
- [[USART1_TDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
