---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 3d1225c551df
---
# RCC_APB1SMENR1.USART2SMEN

**USART2 clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_APB1SMENR1]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB1SMENR1_USART2SMEN`, `RCC_APB1SMENR1_USART2SMEN_Msk`, `RCC_APB1SMENR1_USART2SMEN_Pos` |

## In C
```c
RCC->APB1SMENR1 |= RCC_APB1SMENR1_USART2SMEN;    // set
RCC->APB1SMENR1 &= ~RCC_APB1SMENR1_USART2SMEN;   // clear
if (RCC->APB1SMENR1 & RCC_APB1SMENR1_USART2SMEN) { }  // test
```

## Related
- [[RCC_APB1SMENR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
