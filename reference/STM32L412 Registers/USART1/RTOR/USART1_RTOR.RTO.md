---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 7e69f53c48f5
---
# USART1_RTOR.RTO

**Receiver timeout value**

| | |
|---|---|
| Register | [[USART1_RTOR]] |
| Bits | `[23:0]` (24 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RTOR_RTO`, `USART_RTOR_RTO_Msk`, `USART_RTOR_RTO_Pos` |

## In C
```c
uint32_t v = (USART1->RTOR & USART_RTOR_RTO_Msk) >> USART_RTOR_RTO_Pos;  // read
USART1->RTOR = (USART1->RTOR & ~USART_RTOR_RTO_Msk) | (new_value << USART_RTOR_RTO_Pos);  // write
```

## Driver functions that use it
[[LL_USART_GetRxTimeout]], [[LL_USART_SetRxTimeout]]

## Related
- [[USART1_RTOR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
