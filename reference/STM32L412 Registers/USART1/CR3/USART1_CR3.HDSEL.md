---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 9a41cf531d2b
---
# USART1_CR3.HDSEL

**Half-duplex selection**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_HDSEL`, `USART_CR3_HDSEL_Msk`, `USART_CR3_HDSEL_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_HDSEL;    // set
USART1->CR3 &= ~USART_CR3_HDSEL;   // clear
if (USART1->CR3 & USART_CR3_HDSEL) { }  // test
```

## Driver functions that use it
[[LL_USART_ConfigAsyncMode]], [[LL_USART_ConfigLINMode]], [[LL_USART_ConfigSyncMode]], [[LL_USART_DisableHalfDuplex]], [[LL_USART_EnableHalfDuplex]], [[LL_USART_IsEnabledHalfDuplex]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
