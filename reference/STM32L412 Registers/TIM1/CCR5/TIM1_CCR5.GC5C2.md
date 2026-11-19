---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 0d76d4932cf5
---
# TIM1_CCR5.GC5C2

**Group Channel 5 and Channel 2**

| | |
|---|---|
| Register | [[TIM1_CCR5]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCR5_GC5C2`, `TIM_CCR5_GC5C2_Msk`, `TIM_CCR5_GC5C2_Pos` |

## In C
```c
TIM1->CCR5 |= TIM_CCR5_GC5C2;    // set
TIM1->CCR5 &= ~TIM_CCR5_GC5C2;   // clear
if (TIM1->CCR5 & TIM_CCR5_GC5C2) { }  // test
```

## Related
- [[TIM1_CCR5]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
