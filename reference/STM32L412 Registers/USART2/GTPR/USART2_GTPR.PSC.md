---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 8831984a1a56
---
# USART2_GTPR.PSC

**Prescaler value**

| | |
|---|---|
| Register | [[USART2_GTPR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_GTPR_PSC`, `USART_GTPR_PSC_Msk`, `USART_GTPR_PSC_Pos` |

## In C
```c
uint32_t v = (USART2->GTPR & USART_GTPR_PSC_Msk) >> USART_GTPR_PSC_Pos;  // read
USART2->GTPR = (USART2->GTPR & ~USART_GTPR_PSC_Msk) | (new_value << USART_GTPR_PSC_Pos);  // write
```

## Related
- [[USART2_GTPR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
