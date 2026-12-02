---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 3e033f33f80d
---
# USART1_ICR.PECF

**Parity error clear flag**

| | |
|---|---|
| Register | [[USART1_ICR]] |
| Bits | `[0]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_PECF`, `USART_ICR_PECF_Msk`, `USART_ICR_PECF_Pos` |

## In C
```c
USART1->ICR |= USART_ICR_PECF;    // set
USART1->ICR &= ~USART_ICR_PECF;   // clear
if (USART1->ICR & USART_ICR_PECF) { }  // test
```

## Driver functions that use it
[[LL_USART_ClearFlag_PE]]

## Related
- [[USART1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
