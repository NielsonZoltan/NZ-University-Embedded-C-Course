---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 528f6ae1e827
---
# USART1_CR2.RXINV

**RX pin active level inversion**

| | |
|---|---|
| Register | [[USART1_CR2]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_RXINV`, `USART_CR2_RXINV_Msk`, `USART_CR2_RXINV_Pos` |

## In C
```c
USART1->CR2 |= USART_CR2_RXINV;    // set
USART1->CR2 &= ~USART_CR2_RXINV;   // clear
if (USART1->CR2 & USART_CR2_RXINV) { }  // test
```

## Driver functions that use it
[[LL_USART_GetRXPinLevel]], [[LL_USART_SetRXPinLevel]]

## Related
- [[USART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
