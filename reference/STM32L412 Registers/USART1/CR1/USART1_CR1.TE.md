---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 240e8a3cde42
---
# USART1_CR1.TE

**Transmitter enable**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_TE`, `USART_CR1_TE_Msk`, `USART_CR1_TE_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_TE;    // set
USART1->CR1 &= ~USART_CR1_TE;   // clear
if (USART1->CR1 & USART_CR1_TE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableDirectionTx]], [[LL_USART_EnableDirectionTx]], [[LL_USART_GetTransferDirection]], [[LL_USART_SetTransferDirection]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
