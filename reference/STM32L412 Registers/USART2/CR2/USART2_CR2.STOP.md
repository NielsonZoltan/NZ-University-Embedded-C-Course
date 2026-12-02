---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: e144bccd04fe
---
# USART2_CR2.STOP

**STOP bits**

| | |
|---|---|
| Register | [[USART2_CR2]] |
| Bits | `[13:12]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_STOP`, `USART_CR2_STOP_Msk`, `USART_CR2_STOP_Pos` |

## In C
```c
uint32_t v = (USART2->CR2 & USART_CR2_STOP_Msk) >> USART_CR2_STOP_Pos;  // read
USART2->CR2 = (USART2->CR2 & ~USART_CR2_STOP_Msk) | (new_value << USART_CR2_STOP_Pos);  // write
```

## Related
- [[USART2_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
