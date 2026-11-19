---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 0fc57e422688
---
# LPUART1_ICR.CTSCF

**CTS clear flag**

| | |
|---|---|
| Register | [[LPUART1_ICR]] |
| Bits | `[9]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_CTSCF`, `USART_ICR_CTSCF_Msk`, `USART_ICR_CTSCF_Pos` |

## In C
```c
LPUART1->ICR |= USART_ICR_CTSCF;    // set
LPUART1->ICR &= ~USART_ICR_CTSCF;   // clear
if (LPUART1->ICR & USART_ICR_CTSCF) { }  // test
```

## Driver functions that use it
[[LL_LPUART_ClearFlag_nCTS]]

## Related
- [[LPUART1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
