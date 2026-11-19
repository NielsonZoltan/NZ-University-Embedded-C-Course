---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 0caa6a51fc7a
---
# USART2_CR1.RE

**Receiver enable**

| | |
|---|---|
| Register | [[USART2_CR1]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_RE`, `USART_CR1_RE_Msk`, `USART_CR1_RE_Pos` |

## In C
```c
USART2->CR1 |= USART_CR1_RE;    // set
USART2->CR1 &= ~USART_CR1_RE;   // clear
if (USART2->CR1 & USART_CR1_RE) { }  // test
```

## Related
- [[USART2_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
