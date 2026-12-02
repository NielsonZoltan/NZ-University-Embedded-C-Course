---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 6ab91329156e
---
# USART1_CR2.LINEN

**LIN mode enable**

| | |
|---|---|
| Register | [[USART1_CR2]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_LINEN`, `USART_CR2_LINEN_Msk`, `USART_CR2_LINEN_Pos` |

## In C
```c
USART1->CR2 |= USART_CR2_LINEN;    // set
USART1->CR2 &= ~USART_CR2_LINEN;   // clear
if (USART1->CR2 & USART_CR2_LINEN) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableLIN]], [[LL_USART_EnableLIN]], [[LL_USART_IsEnabledLIN]]

## Related
- [[USART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
