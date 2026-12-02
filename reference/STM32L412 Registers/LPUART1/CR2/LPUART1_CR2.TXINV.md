---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: d7d726bd2b4e
---
# LPUART1_CR2.TXINV

**TX pin active level inversion**

| | |
|---|---|
| Register | [[LPUART1_CR2]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_TXINV`, `USART_CR2_TXINV_Msk`, `USART_CR2_TXINV_Pos` |

## In C
```c
LPUART1->CR2 |= USART_CR2_TXINV;    // set
LPUART1->CR2 &= ~USART_CR2_TXINV;   // clear
if (LPUART1->CR2 & USART_CR2_TXINV) { }  // test
```

## Driver functions that use it
[[LL_LPUART_GetTXPinLevel]], [[LL_LPUART_SetTXPinLevel]]

## Related
- [[LPUART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
