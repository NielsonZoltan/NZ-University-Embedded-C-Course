---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 6879d3fa583f
---
# USART1_ISR.TCBGT

**Transmission complete before guard time completion**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[25]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `USART_ISR_TCBGT`, `USART_ISR_TCBGT_Msk`, `USART_ISR_TCBGT_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_TCBGT;    // set
USART1->ISR &= ~USART_ISR_TCBGT;   // clear
if (USART1->ISR & USART_ISR_TCBGT) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_TCBGT]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
