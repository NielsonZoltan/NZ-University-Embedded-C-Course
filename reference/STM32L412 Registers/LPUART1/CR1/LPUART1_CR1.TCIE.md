---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: f9d4e4c90fb7
---
# LPUART1_CR1.TCIE

**Transmission complete interrupt enable**

| | |
|---|---|
| Register | [[LPUART1_CR1]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_TCIE`, `USART_CR1_TCIE_Msk`, `USART_CR1_TCIE_Pos` |

## In C
```c
LPUART1->CR1 |= USART_CR1_TCIE;    // set
LPUART1->CR1 &= ~USART_CR1_TCIE;   // clear
if (LPUART1->CR1 & USART_CR1_TCIE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableIT_TC]], [[LL_LPUART_EnableIT_TC]], [[LL_LPUART_IsEnabledIT_TC]]

## Related
- [[LPUART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
