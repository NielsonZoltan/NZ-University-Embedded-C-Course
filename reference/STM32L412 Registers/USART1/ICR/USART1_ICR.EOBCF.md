---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: e0dd68a0a596
---
# USART1_ICR.EOBCF

**End of block clear flag**

| | |
|---|---|
| Register | [[USART1_ICR]] |
| Bits | `[12]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_EOBCF`, `USART_ICR_EOBCF_Msk`, `USART_ICR_EOBCF_Pos` |

## In C
```c
USART1->ICR |= USART_ICR_EOBCF;    // set
USART1->ICR &= ~USART_ICR_EOBCF;   // clear
if (USART1->ICR & USART_ICR_EOBCF) { }  // test
```

## Driver functions that use it
[[LL_USART_ClearFlag_EOB]]

## Related
- [[USART1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
