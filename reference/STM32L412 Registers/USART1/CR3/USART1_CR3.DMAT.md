---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 4017de849817
---
# USART1_CR3.DMAT

**DMA enable transmitter**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_DMAT`, `USART_CR3_DMAT_Msk`, `USART_CR3_DMAT_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_DMAT;    // set
USART1->CR3 &= ~USART_CR3_DMAT;   // clear
if (USART1->CR3 & USART_CR3_DMAT) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableDMAReq_TX]], [[LL_USART_EnableDMAReq_TX]], [[LL_USART_IsEnabledDMAReq_TX]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
