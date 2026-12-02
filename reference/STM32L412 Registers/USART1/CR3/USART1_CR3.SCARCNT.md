---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: d458a58d6d96
---
# USART1_CR3.SCARCNT

**Smartcard auto-retry count**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[19:17]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_SCARCNT`, `USART_CR3_SCARCNT_Msk`, `USART_CR3_SCARCNT_Pos` |

## In C
```c
uint32_t v = (USART1->CR3 & USART_CR3_SCARCNT_Msk) >> USART_CR3_SCARCNT_Pos;  // read
USART1->CR3 = (USART1->CR3 & ~USART_CR3_SCARCNT_Msk) | (new_value << USART_CR3_SCARCNT_Pos);  // write
```

## Driver functions that use it
[[LL_USART_GetSmartcardAutoRetryCount]], [[LL_USART_SetSmartcardAutoRetryCount]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
