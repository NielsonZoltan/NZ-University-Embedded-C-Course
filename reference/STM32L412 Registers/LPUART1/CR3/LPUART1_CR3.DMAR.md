---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 51dd955525b0
---
# LPUART1_CR3.DMAR

**DMA enable receiver**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_DMAR`, `USART_CR3_DMAR_Msk`, `USART_CR3_DMAR_Pos` |

## In C
```c
LPUART1->CR3 |= USART_CR3_DMAR;    // set
LPUART1->CR3 &= ~USART_CR3_DMAR;   // clear
if (LPUART1->CR3 & USART_CR3_DMAR) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableDMAReq_RX]], [[LL_LPUART_EnableDMAReq_RX]], [[LL_LPUART_IsEnabledDMAReq_RX]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
