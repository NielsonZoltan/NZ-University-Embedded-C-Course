---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: cafd4c67375f
---
# USART2_CR1.TXEIE

**interrupt enable**

| | |
|---|---|
| Register | [[USART2_CR1]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_TXEIE`, `USART_CR1_TXEIE_Msk`, `USART_CR1_TXEIE_Pos` |

## In C
```c
USART2->CR1 |= USART_CR1_TXEIE;    // set
USART2->CR1 &= ~USART_CR1_TXEIE;   // clear
if (USART2->CR1 & USART_CR1_TXEIE) { }  // test
```

## Related
- [[USART2_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
