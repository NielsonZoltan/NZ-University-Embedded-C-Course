---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 0900377a00a2
---
# USART1_CR3.DDRE

**DMA Disable on Reception Error**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_DDRE`, `USART_CR3_DDRE_Msk`, `USART_CR3_DDRE_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_DDRE;    // set
USART1->CR3 &= ~USART_CR3_DDRE;   // clear
if (USART1->CR3 & USART_CR3_DDRE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableDMADeactOnRxErr]], [[LL_USART_EnableDMADeactOnRxErr]], [[LL_USART_IsEnabledDMADeactOnRxErr]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
