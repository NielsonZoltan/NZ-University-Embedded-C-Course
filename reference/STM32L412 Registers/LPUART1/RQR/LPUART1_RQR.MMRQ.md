---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 9d7e6d50c0c4
---
# LPUART1_RQR.MMRQ

**Mute mode request**

| | |
|---|---|
| Register | [[LPUART1_RQR]] |
| Bits | `[2]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RQR_MMRQ`, `USART_RQR_MMRQ_Msk`, `USART_RQR_MMRQ_Pos` |

## In C
```c
LPUART1->RQR |= USART_RQR_MMRQ;    // set
LPUART1->RQR &= ~USART_RQR_MMRQ;   // clear
if (LPUART1->RQR & USART_RQR_MMRQ) { }  // test
```

## Driver functions that use it
[[LL_LPUART_RequestEnterMuteMode]]

## Related
- [[LPUART1_RQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
