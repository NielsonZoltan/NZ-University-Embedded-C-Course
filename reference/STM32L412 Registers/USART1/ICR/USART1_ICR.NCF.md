---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: e365b22aaa36
---
# USART1_ICR.NCF

**Noise detected clear flag**

| | |
|---|---|
| Register | [[USART1_ICR]] |
| Bits | `[2]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ICR_NCF`, `USART_ICR_NCF_Msk`, `USART_ICR_NCF_Pos` |

## In C
```c
USART1->ICR |= USART_ICR_NCF;    // set
USART1->ICR &= ~USART_ICR_NCF;   // clear
if (USART1->ICR & USART_ICR_NCF) { }  // test
```

## Related
- [[USART1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
