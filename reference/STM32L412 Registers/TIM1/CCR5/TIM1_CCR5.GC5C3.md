---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: e7567e72fde6
---
# TIM1_CCR5.GC5C3

**Group Channel 5 and Channel 3**

| | |
|---|---|
| Register | [[TIM1_CCR5]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCR5_GC5C3`, `TIM_CCR5_GC5C3_Msk`, `TIM_CCR5_GC5C3_Pos` |

## In C
```c
TIM1->CCR5 |= TIM_CCR5_GC5C3;    // set
TIM1->CCR5 &= ~TIM_CCR5_GC5C3;   // clear
if (TIM1->CCR5 & TIM_CCR5_GC5C3) { }  // test
```

## Related
- [[TIM1_CCR5]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
