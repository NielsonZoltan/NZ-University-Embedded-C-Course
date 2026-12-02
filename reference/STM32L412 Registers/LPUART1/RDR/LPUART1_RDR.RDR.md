---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 618acb4222c6
---
# LPUART1_RDR.RDR

**Receive data value**

| | |
|---|---|
| Register | [[LPUART1_RDR]] |
| Bits | `[8:0]` (9 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RDR_RDR`, `USART_RDR_RDR_Msk`, `USART_RDR_RDR_Pos` |

## In C
```c
uint32_t v = (LPUART1->RDR & USART_RDR_RDR_Msk) >> USART_RDR_RDR_Pos;  // read
LPUART1->RDR = (LPUART1->RDR & ~USART_RDR_RDR_Msk) | (new_value << USART_RDR_RDR_Pos);  // write
```

## Driver functions that use it
[[LL_LPUART_ReceiveData8]], [[LL_LPUART_ReceiveData9]]

## Related
- [[LPUART1_RDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
