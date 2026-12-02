---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: fb56cf53e87d
---
# RCC_CCIPR.USART3SEL

**USART3 clock source selection**

| | |
|---|---|
| Register | [[RCC_CCIPR]] |
| Bits | `[5:4]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CCIPR_USART3SEL`, `RCC_CCIPR_USART3SEL_Msk`, `RCC_CCIPR_USART3SEL_Pos` |

## In C
```c
uint32_t v = (RCC->CCIPR & RCC_CCIPR_USART3SEL_Msk) >> RCC_CCIPR_USART3SEL_Pos;  // read
RCC->CCIPR = (RCC->CCIPR & ~RCC_CCIPR_USART3SEL_Msk) | (new_value << RCC_CCIPR_USART3SEL_Pos);  // write
```

## Related
- [[RCC_CCIPR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
