---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: c7cd3ef45cf7
---
# TIM16_CR1.UDIS

**Update disable**

| | |
|---|---|
| Register | [[TIM16_CR1]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_UDIS`, `TIM_CR1_UDIS_Msk`, `TIM_CR1_UDIS_Pos` |

## In C
```c
TIM16->CR1 |= TIM_CR1_UDIS;    // set
TIM16->CR1 &= ~TIM_CR1_UDIS;   // clear
if (TIM16->CR1 & TIM_CR1_UDIS) { }  // test
```

## Related
- [[TIM16_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
