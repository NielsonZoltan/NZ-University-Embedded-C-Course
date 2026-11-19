---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 94be90b87689
---
# LPUART1_RQR.SBKRQ

**Send break request**

| | |
|---|---|
| Register | [[LPUART1_RQR]] |
| Bits | `[1]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RQR_SBKRQ`, `USART_RQR_SBKRQ_Msk`, `USART_RQR_SBKRQ_Pos` |

## In C
```c
LPUART1->RQR |= USART_RQR_SBKRQ;    // set
LPUART1->RQR &= ~USART_RQR_SBKRQ;   // clear
if (LPUART1->RQR & USART_RQR_SBKRQ) { }  // test
```

## Driver functions that use it
[[LL_LPUART_RequestBreakSending]]

## Related
- [[LPUART1_RQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
