---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 9c40d0392a9a
---
# USART1_CR2.SWAP

**Swap TX/RX pins**

| | |
|---|---|
| Register | [[USART1_CR2]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_SWAP`, `USART_CR2_SWAP_Msk`, `USART_CR2_SWAP_Pos` |

## In C
```c
USART1->CR2 |= USART_CR2_SWAP;    // set
USART1->CR2 &= ~USART_CR2_SWAP;   // clear
if (USART1->CR2 & USART_CR2_SWAP) { }  // test
```

## Driver functions that use it
[[LL_USART_GetTXRXSwap]], [[LL_USART_SetTXRXSwap]]

## Related
- [[USART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
