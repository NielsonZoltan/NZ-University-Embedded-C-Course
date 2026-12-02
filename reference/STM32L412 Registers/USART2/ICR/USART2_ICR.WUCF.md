---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 89ba9ec1225d
---
# USART2_ICR.WUCF

**Wakeup from Stop mode clear flag**

| | |
|---|---|
| Register | [[USART2_ICR]] |
| Bits | `[20]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_WUCF`, `USART_ICR_WUCF_Msk`, `USART_ICR_WUCF_Pos` |

## In C
```c
USART2->ICR |= USART_ICR_WUCF;    // set
USART2->ICR &= ~USART_ICR_WUCF;   // clear
if (USART2->ICR & USART_ICR_WUCF) { }  // test
```

## Related
- [[USART2_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
