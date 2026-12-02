---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: f8472d2b9d35
---
# USART2_ISR.TXE

**TXE**

| | |
|---|---|
| Register | [[USART2_ISR]] |
| Bits | `[7]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `USART_ISR_TXE`, `USART_ISR_TXE_Msk`, `USART_ISR_TXE_Pos` |

## In C
```c
USART2->ISR |= USART_ISR_TXE;    // set
USART2->ISR &= ~USART_ISR_TXE;   // clear
if (USART2->ISR & USART_ISR_TXE) { }  // test
```

## Related
- [[USART2_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
