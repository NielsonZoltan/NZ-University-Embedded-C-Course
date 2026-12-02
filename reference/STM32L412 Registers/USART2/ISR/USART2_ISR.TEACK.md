---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: e33175a6b1a9
---
# USART2_ISR.TEACK

**TEACK**

| | |
|---|---|
| Register | [[USART2_ISR]] |
| Bits | `[21]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_TEACK`, `USART_ISR_TEACK_Msk`, `USART_ISR_TEACK_Pos` |

## In C
```c
USART2->ISR |= USART_ISR_TEACK;    // set
USART2->ISR &= ~USART_ISR_TEACK;   // clear
if (USART2->ISR & USART_ISR_TEACK) { }  // test
```

## Related
- [[USART2_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
