---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 565fe393f2c6
---
# USART2_ICR.IDLECF

**Idle line detected clear flag**

| | |
|---|---|
| Register | [[USART2_ICR]] |
| Bits | `[4]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_IDLECF`, `USART_ICR_IDLECF_Msk`, `USART_ICR_IDLECF_Pos` |

## In C
```c
USART2->ICR |= USART_ICR_IDLECF;    // set
USART2->ICR &= ~USART_ICR_IDLECF;   // clear
if (USART2->ICR & USART_ICR_IDLECF) { }  // test
```

## Related
- [[USART2_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
