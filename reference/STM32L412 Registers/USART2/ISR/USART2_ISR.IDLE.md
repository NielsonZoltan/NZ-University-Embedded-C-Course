---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: d4468d20cccc
---
# USART2_ISR.IDLE

**IDLE**

| | |
|---|---|
| Register | [[USART2_ISR]] |
| Bits | `[4]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_IDLE`, `USART_ISR_IDLE_Msk`, `USART_ISR_IDLE_Pos` |

## In C
```c
USART2->ISR |= USART_ISR_IDLE;    // set
USART2->ISR &= ~USART_ISR_IDLE;   // clear
if (USART2->ISR & USART_ISR_IDLE) { }  // test
```

## Related
- [[USART2_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
