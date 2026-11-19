---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: bc422638ce88
---
# LPUART1_ISR.TXE

**TXE**

| | |
|---|---|
| Register | [[LPUART1_ISR]] |
| Bits | `[7]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `USART_ISR_TXE`, `USART_ISR_TXE_Msk`, `USART_ISR_TXE_Pos` |

## In C
```c
LPUART1->ISR |= USART_ISR_TXE;    // set
LPUART1->ISR &= ~USART_ISR_TXE;   // clear
if (LPUART1->ISR & USART_ISR_TXE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_IsActiveFlag_TXE]]

## Related
- [[LPUART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
