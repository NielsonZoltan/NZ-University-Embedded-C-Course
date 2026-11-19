---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: da417a3ce268
---
# LPUART1_CR3.OVRDIS

**Overrun Disable**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_OVRDIS`, `USART_CR3_OVRDIS_Msk`, `USART_CR3_OVRDIS_Pos` |

## In C
```c
LPUART1->CR3 |= USART_CR3_OVRDIS;    // set
LPUART1->CR3 &= ~USART_CR3_OVRDIS;   // clear
if (LPUART1->CR3 & USART_CR3_OVRDIS) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableOverrunDetect]], [[LL_LPUART_EnableOverrunDetect]], [[LL_LPUART_IsEnabledOverrunDetect]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
