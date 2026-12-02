---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: f43a98b8183d
---
# USART1_GTPR.GT

**Guard time value**

| | |
|---|---|
| Register | [[USART1_GTPR]] |
| Bits | `[15:8]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_GTPR_GT`, `USART_GTPR_GT_Msk`, `USART_GTPR_GT_Pos` |

## In C
```c
uint32_t v = (USART1->GTPR & USART_GTPR_GT_Msk) >> USART_GTPR_GT_Pos;  // read
USART1->GTPR = (USART1->GTPR & ~USART_GTPR_GT_Msk) | (new_value << USART_GTPR_GT_Pos);  // write
```

## Driver functions that use it
[[LL_USART_GetSmartcardGuardTime]], [[LL_USART_SetSmartcardGuardTime]]

## Related
- [[USART1_GTPR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
