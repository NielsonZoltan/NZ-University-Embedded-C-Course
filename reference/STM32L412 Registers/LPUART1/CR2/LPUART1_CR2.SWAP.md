---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: c841e17fd139
---
# LPUART1_CR2.SWAP

**Swap TX/RX pins**

| | |
|---|---|
| Register | [[LPUART1_CR2]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_SWAP`, `USART_CR2_SWAP_Msk`, `USART_CR2_SWAP_Pos` |

## In C
```c
LPUART1->CR2 |= USART_CR2_SWAP;    // set
LPUART1->CR2 &= ~USART_CR2_SWAP;   // clear
if (LPUART1->CR2 & USART_CR2_SWAP) { }  // test
```

## Driver functions that use it
[[LL_LPUART_GetTXRXSwap]], [[LL_LPUART_SetTXRXSwap]]

## Related
- [[LPUART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
