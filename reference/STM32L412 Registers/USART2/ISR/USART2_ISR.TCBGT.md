---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: e069ed9d8af6
---
# USART2_ISR.TCBGT

**Transmission complete before guard time completion**

| | |
|---|---|
| Register | [[USART2_ISR]] |
| Bits | `[25]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `USART_ISR_TCBGT`, `USART_ISR_TCBGT_Msk`, `USART_ISR_TCBGT_Pos` |

## In C
```c
USART2->ISR |= USART_ISR_TCBGT;    // set
USART2->ISR &= ~USART_ISR_TCBGT;   // clear
if (USART2->ISR & USART_ISR_TCBGT) { }  // test
```

## Related
- [[USART2_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
