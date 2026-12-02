---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: d8127438ba38
---
# TIM15_CR1.URS

**Update request source**

| | |
|---|---|
| Register | [[TIM15_CR1]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_URS`, `TIM_CR1_URS_Msk`, `TIM_CR1_URS_Pos` |

## In C
```c
TIM15->CR1 |= TIM_CR1_URS;    // set
TIM15->CR1 &= ~TIM_CR1_URS;   // clear
if (TIM15->CR1 & TIM_CR1_URS) { }  // test
```

## Related
- [[TIM15_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
