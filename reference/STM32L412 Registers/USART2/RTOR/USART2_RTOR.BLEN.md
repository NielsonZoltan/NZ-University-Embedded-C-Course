---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: cbe5d4130788
---
# USART2_RTOR.BLEN

**Block Length**

| | |
|---|---|
| Register | [[USART2_RTOR]] |
| Bits | `[31:24]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_RTOR_BLEN`, `USART_RTOR_BLEN_Msk`, `USART_RTOR_BLEN_Pos` |

## In C
```c
uint32_t v = (USART2->RTOR & USART_RTOR_BLEN_Msk) >> USART_RTOR_BLEN_Pos;  // read
USART2->RTOR = (USART2->RTOR & ~USART_RTOR_BLEN_Msk) | (new_value << USART_RTOR_BLEN_Pos);  // write
```

## Related
- [[USART2_RTOR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
