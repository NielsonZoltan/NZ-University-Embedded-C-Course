---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 76c6a3d2a766
---
# USART1_RQR.ABRRQ

**Auto baud rate request**

| | |
|---|---|
| Register | [[USART1_RQR]] |
| Bits | `[0]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RQR_ABRRQ`, `USART_RQR_ABRRQ_Msk`, `USART_RQR_ABRRQ_Pos` |

## In C
```c
USART1->RQR |= USART_RQR_ABRRQ;    // set
USART1->RQR &= ~USART_RQR_ABRRQ;   // clear
if (USART1->RQR & USART_RQR_ABRRQ) { }  // test
```

## Driver functions that use it
[[LL_USART_RequestAutoBaudRate]]

## Related
- [[USART1_RQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
