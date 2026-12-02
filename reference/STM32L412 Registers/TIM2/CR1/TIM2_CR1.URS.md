---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 6c7d0d26dbb2
---
# TIM2_CR1.URS

**Update request source**

| | |
|---|---|
| Register | [[TIM2_CR1]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_URS`, `TIM_CR1_URS_Msk`, `TIM_CR1_URS_Pos` |

## In C
```c
TIM2->CR1 |= TIM_CR1_URS;    // set
TIM2->CR1 &= ~TIM_CR1_URS;   // clear
if (TIM2->CR1 & TIM_CR1_URS) { }  // test
```

## Related
- [[TIM2_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
