---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 5f977bef9134
---
# LPUART1_CR3.WUS

**Wakeup from Stop mode interrupt flag selection**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[21:20]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_WUS`, `USART_CR3_WUS_Msk`, `USART_CR3_WUS_Pos` |

## In C
```c
uint32_t v = (LPUART1->CR3 & USART_CR3_WUS_Msk) >> USART_CR3_WUS_Pos;  // read
LPUART1->CR3 = (LPUART1->CR3 & ~USART_CR3_WUS_Msk) | (new_value << USART_CR3_WUS_Pos);  // write
```

## Driver functions that use it
[[LL_LPUART_GetWKUPType]], [[LL_LPUART_SetWKUPType]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
