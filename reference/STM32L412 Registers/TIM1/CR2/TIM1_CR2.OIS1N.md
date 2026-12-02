---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: cf0e76d0c75f
---
# TIM1_CR2.OIS1N

**Output Idle state 1**

| | |
|---|---|
| Register | [[TIM1_CR2]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_OIS1N`, `TIM_CR2_OIS1N_Msk`, `TIM_CR2_OIS1N_Pos` |

## In C
```c
TIM1->CR2 |= TIM_CR2_OIS1N;    // set
TIM1->CR2 &= ~TIM_CR2_OIS1N;   // clear
if (TIM1->CR2 & TIM_CR2_OIS1N) { }  // test
```

## Related
- [[TIM1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
