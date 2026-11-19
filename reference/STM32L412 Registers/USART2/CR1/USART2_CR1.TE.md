---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 00a349e4a51d
---
# USART2_CR1.TE

**Transmitter enable**

| | |
|---|---|
| Register | [[USART2_CR1]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_TE`, `USART_CR1_TE_Msk`, `USART_CR1_TE_Pos` |

## In C
```c
USART2->CR1 |= USART_CR1_TE;    // set
USART2->CR1 &= ~USART_CR1_TE;   // clear
if (USART2->CR1 & USART_CR1_TE) { }  // test
```

## Related
- [[USART2_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
