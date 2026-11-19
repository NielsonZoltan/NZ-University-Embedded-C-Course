---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 8d6b8f0cdcea
---
# USART2_CR1.PEIE

**PE interrupt enable**

| | |
|---|---|
| Register | [[USART2_CR1]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_PEIE`, `USART_CR1_PEIE_Msk`, `USART_CR1_PEIE_Pos` |

## In C
```c
USART2->CR1 |= USART_CR1_PEIE;    // set
USART2->CR1 &= ~USART_CR1_PEIE;   // clear
if (USART2->CR1 & USART_CR1_PEIE) { }  // test
```

## Related
- [[USART2_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
