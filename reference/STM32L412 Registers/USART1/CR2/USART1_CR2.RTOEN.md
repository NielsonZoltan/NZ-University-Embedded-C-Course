---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 3f36977d4a18
---
# USART1_CR2.RTOEN

**Receiver timeout enable**

| | |
|---|---|
| Register | [[USART1_CR2]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_RTOEN`, `USART_CR2_RTOEN_Msk`, `USART_CR2_RTOEN_Pos` |

## In C
```c
USART1->CR2 |= USART_CR2_RTOEN;    // set
USART1->CR2 &= ~USART_CR2_RTOEN;   // clear
if (USART1->CR2 & USART_CR2_RTOEN) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableRxTimeout]], [[LL_USART_EnableRxTimeout]], [[LL_USART_IsEnabledRxTimeout]]

## Related
- [[USART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
