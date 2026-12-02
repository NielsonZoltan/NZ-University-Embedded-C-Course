---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 4c09f89d9b48
---
# USART1_ICR.FECF

**Framing error clear flag**

| | |
|---|---|
| Register | [[USART1_ICR]] |
| Bits | `[1]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_FECF`, `USART_ICR_FECF_Msk`, `USART_ICR_FECF_Pos` |

## In C
```c
USART1->ICR |= USART_ICR_FECF;    // set
USART1->ICR &= ~USART_ICR_FECF;   // clear
if (USART1->ICR & USART_ICR_FECF) { }  // test
```

## Driver functions that use it
[[LL_USART_ClearFlag_FE]]

## Related
- [[USART1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
