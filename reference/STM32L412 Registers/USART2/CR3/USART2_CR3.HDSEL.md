---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 31a909da39cf
---
# USART2_CR3.HDSEL

**Half-duplex selection**

| | |
|---|---|
| Register | [[USART2_CR3]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_HDSEL`, `USART_CR3_HDSEL_Msk`, `USART_CR3_HDSEL_Pos` |

## In C
```c
USART2->CR3 |= USART_CR3_HDSEL;    // set
USART2->CR3 &= ~USART_CR3_HDSEL;   // clear
if (USART2->CR3 & USART_CR3_HDSEL) { }  // test
```

## Related
- [[USART2_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
