---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: c0cef1736d79
---
# LPUART1_RQR.RXFRQ

**Receive data flush request**

| | |
|---|---|
| Register | [[LPUART1_RQR]] |
| Bits | `[3]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RQR_RXFRQ`, `USART_RQR_RXFRQ_Msk`, `USART_RQR_RXFRQ_Pos` |

## In C
```c
LPUART1->RQR |= USART_RQR_RXFRQ;    // set
LPUART1->RQR &= ~USART_RQR_RXFRQ;   // clear
if (LPUART1->RQR & USART_RQR_RXFRQ) { }  // test
```

## Driver functions that use it
[[LL_LPUART_RequestRxDataFlush]]

## Related
- [[LPUART1_RQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
