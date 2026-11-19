---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 6cc7ec754454
---
# USART2_RDR.RDR

**Receive data value**

| | |
|---|---|
| Register | [[USART2_RDR]] |
| Bits | `[8:0]` (9 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RDR_RDR`, `USART_RDR_RDR_Msk`, `USART_RDR_RDR_Pos` |

## In C
```c
uint32_t v = (USART2->RDR & USART_RDR_RDR_Msk) >> USART_RDR_RDR_Pos;  // read
USART2->RDR = (USART2->RDR & ~USART_RDR_RDR_Msk) | (new_value << USART_RDR_RDR_Pos);  // write
```

## Related
- [[USART2_RDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
