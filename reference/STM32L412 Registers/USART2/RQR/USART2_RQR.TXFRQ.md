---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 431d6ce73115
---
# USART2_RQR.TXFRQ

**Transmit data flush request**

| | |
|---|---|
| Register | [[USART2_RQR]] |
| Bits | `[4]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RQR_TXFRQ`, `USART_RQR_TXFRQ_Msk`, `USART_RQR_TXFRQ_Pos` |

## In C
```c
USART2->RQR |= USART_RQR_TXFRQ;    // set
USART2->RQR &= ~USART_RQR_TXFRQ;   // clear
if (USART2->RQR & USART_RQR_TXFRQ) { }  // test
```

## Related
- [[USART2_RQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
