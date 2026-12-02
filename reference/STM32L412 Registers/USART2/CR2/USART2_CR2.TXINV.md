---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 2aecda137e84
---
# USART2_CR2.TXINV

**TX pin active level inversion**

| | |
|---|---|
| Register | [[USART2_CR2]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_TXINV`, `USART_CR2_TXINV_Msk`, `USART_CR2_TXINV_Pos` |

## In C
```c
USART2->CR2 |= USART_CR2_TXINV;    // set
USART2->CR2 &= ~USART_CR2_TXINV;   // clear
if (USART2->CR2 & USART_CR2_TXINV) { }  // test
```

## Related
- [[USART2_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
