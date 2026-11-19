---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 207fc7b53478
---
# USART2_CR2.ADDM7

**7-bit Address Detection/4-bit Address Detection**

| | |
|---|---|
| Register | [[USART2_CR2]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_ADDM7`, `USART_CR2_ADDM7_Msk`, `USART_CR2_ADDM7_Pos` |

## In C
```c
USART2->CR2 |= USART_CR2_ADDM7;    // set
USART2->CR2 &= ~USART_CR2_ADDM7;   // clear
if (USART2->CR2 & USART_CR2_ADDM7) { }  // test
```

## Related
- [[USART2_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
