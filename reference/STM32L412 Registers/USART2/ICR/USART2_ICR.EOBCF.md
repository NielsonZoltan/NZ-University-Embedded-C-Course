---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 765236970961
---
# USART2_ICR.EOBCF

**End of block clear flag**

| | |
|---|---|
| Register | [[USART2_ICR]] |
| Bits | `[12]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_EOBCF`, `USART_ICR_EOBCF_Msk`, `USART_ICR_EOBCF_Pos` |

## In C
```c
USART2->ICR |= USART_ICR_EOBCF;    // set
USART2->ICR &= ~USART_ICR_EOBCF;   // clear
if (USART2->ICR & USART_ICR_EOBCF) { }  // test
```

## Related
- [[USART2_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
