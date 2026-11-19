---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: c8eb4cfae5c5
---
# RCC_APB1ENR1.USART2EN

**USART2 clock enable**

| | |
|---|---|
| Register | [[RCC_APB1ENR1]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1ENR1_USART2EN`, `RCC_APB1ENR1_USART2EN_Msk`, `RCC_APB1ENR1_USART2EN_Pos` |

## In C
```c
RCC->APB1ENR1 |= RCC_APB1ENR1_USART2EN;    // set
RCC->APB1ENR1 &= ~RCC_APB1ENR1_USART2EN;   // clear
if (RCC->APB1ENR1 & RCC_APB1ENR1_USART2EN) { }  // test
```

## Related
- [[RCC_APB1ENR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
