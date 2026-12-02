---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 75fc66ee3fb5
---
# USART1_CR3.IREN

**Ir mode enable**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_IREN`, `USART_CR3_IREN_Msk`, `USART_CR3_IREN_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_IREN;    // set
USART1->CR3 &= ~USART_CR3_IREN;   // clear
if (USART1->CR3 & USART_CR3_IREN) { }  // test
```

## Driver functions that use it
[[LL_USART_ConfigHalfDuplexMode]], [[LL_USART_ConfigIrdaMode]], [[LL_USART_ConfigMultiProcessMode]], [[LL_USART_DisableIrda]], [[LL_USART_EnableIrda]], [[LL_USART_IsEnabledIrda]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
