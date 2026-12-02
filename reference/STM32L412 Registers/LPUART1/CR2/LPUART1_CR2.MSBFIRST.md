---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 6b09f2d9fb6b
---
# LPUART1_CR2.MSBFIRST

**Most significant bit first**

| | |
|---|---|
| Register | [[LPUART1_CR2]] |
| Bits | `[19]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_MSBFIRST`, `USART_CR2_MSBFIRST_Msk`, `USART_CR2_MSBFIRST_Pos` |

## In C
```c
LPUART1->CR2 |= USART_CR2_MSBFIRST;    // set
LPUART1->CR2 &= ~USART_CR2_MSBFIRST;   // clear
if (LPUART1->CR2 & USART_CR2_MSBFIRST) { }  // test
```

## Driver functions that use it
[[LL_LPUART_GetTransferBitOrder]], [[LL_LPUART_SetTransferBitOrder]]

## Related
- [[LPUART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
