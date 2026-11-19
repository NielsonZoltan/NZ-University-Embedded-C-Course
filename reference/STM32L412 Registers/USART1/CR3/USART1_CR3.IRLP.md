---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 7a6f71016680
---
# USART1_CR3.IRLP

**Ir low-power**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_IRLP`, `USART_CR3_IRLP_Msk`, `USART_CR3_IRLP_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_IRLP;    // set
USART1->CR3 &= ~USART_CR3_IRLP;   // clear
if (USART1->CR3 & USART_CR3_IRLP) { }  // test
```

## Driver functions that use it
[[LL_USART_GetIrdaPowerMode]], [[LL_USART_SetIrdaPowerMode]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
