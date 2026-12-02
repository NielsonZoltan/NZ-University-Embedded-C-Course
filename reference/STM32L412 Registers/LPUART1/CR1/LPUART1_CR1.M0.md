---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 5b26d1dc5070
---
# LPUART1_CR1.M0

**Word length**

| | |
|---|---|
| Register | [[LPUART1_CR1]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_M0`, `USART_CR1_M0_Msk`, `USART_CR1_M0_Pos` |

## In C
```c
LPUART1->CR1 |= USART_CR1_M0;    // set
LPUART1->CR1 &= ~USART_CR1_M0;   // clear
if (LPUART1->CR1 & USART_CR1_M0) { }  // test
```

## Related
- [[LPUART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
