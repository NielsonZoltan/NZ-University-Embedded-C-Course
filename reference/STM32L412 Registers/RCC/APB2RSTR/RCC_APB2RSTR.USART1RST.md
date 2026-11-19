---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: a06835938a5f
---
# RCC_APB2RSTR.USART1RST

**USART1 reset**

| | |
|---|---|
| Register | [[RCC_APB2RSTR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB2RSTR_USART1RST`, `RCC_APB2RSTR_USART1RST_Msk`, `RCC_APB2RSTR_USART1RST_Pos` |

## In C
```c
RCC->APB2RSTR |= RCC_APB2RSTR_USART1RST;    // set
RCC->APB2RSTR &= ~RCC_APB2RSTR_USART1RST;   // clear
if (RCC->APB2RSTR & RCC_APB2RSTR_USART1RST) { }  // test
```

## Related
- [[RCC_APB2RSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
