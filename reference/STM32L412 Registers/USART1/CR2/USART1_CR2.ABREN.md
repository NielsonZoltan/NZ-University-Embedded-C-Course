---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: a5e46321b5d2
---
# USART1_CR2.ABREN

**Auto baud rate enable**

| | |
|---|---|
| Register | [[USART1_CR2]] |
| Bits | `[20]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_ABREN`, `USART_CR2_ABREN_Msk`, `USART_CR2_ABREN_Pos` |

## In C
```c
USART1->CR2 |= USART_CR2_ABREN;    // set
USART1->CR2 &= ~USART_CR2_ABREN;   // clear
if (USART1->CR2 & USART_CR2_ABREN) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableAutoBaudRate]], [[LL_USART_EnableAutoBaudRate]], [[LL_USART_IsEnabledAutoBaud]]

## Related
- [[USART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
