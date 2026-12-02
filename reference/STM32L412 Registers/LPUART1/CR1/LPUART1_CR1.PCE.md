---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 987e64ea3c38
---
# LPUART1_CR1.PCE

**Parity control enable**

| | |
|---|---|
| Register | [[LPUART1_CR1]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_PCE`, `USART_CR1_PCE_Msk`, `USART_CR1_PCE_Pos` |

## In C
```c
LPUART1->CR1 |= USART_CR1_PCE;    // set
LPUART1->CR1 &= ~USART_CR1_PCE;   // clear
if (LPUART1->CR1 & USART_CR1_PCE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_GetParity]], [[LL_LPUART_SetParity]]

## Related
- [[LPUART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
