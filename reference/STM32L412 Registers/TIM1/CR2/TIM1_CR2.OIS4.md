---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: c66568787317
---
# TIM1_CR2.OIS4

**Output Idle state 4**

| | |
|---|---|
| Register | [[TIM1_CR2]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_OIS4`, `TIM_CR2_OIS4_Msk`, `TIM_CR2_OIS4_Pos` |

## In C
```c
TIM1->CR2 |= TIM_CR2_OIS4;    // set
TIM1->CR2 &= ~TIM_CR2_OIS4;   // clear
if (TIM1->CR2 & TIM_CR2_OIS4) { }  // test
```

## Related
- [[TIM1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
