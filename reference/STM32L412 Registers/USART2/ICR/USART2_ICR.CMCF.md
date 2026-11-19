---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: d6c17535d300
---
# USART2_ICR.CMCF

**Character match clear flag**

| | |
|---|---|
| Register | [[USART2_ICR]] |
| Bits | `[17]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_CMCF`, `USART_ICR_CMCF_Msk`, `USART_ICR_CMCF_Pos` |

## In C
```c
USART2->ICR |= USART_ICR_CMCF;    // set
USART2->ICR &= ~USART_ICR_CMCF;   // clear
if (USART2->ICR & USART_ICR_CMCF) { }  // test
```

## Related
- [[USART2_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
