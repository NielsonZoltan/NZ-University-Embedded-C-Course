---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: ca20706674b2
---
# TIM2_OR1.ITR1_RMP

**Internal trigger 1 remap**

| | |
|---|---|
| Register | [[TIM2_OR1]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM2_OR1_ITR1_RMP`, `TIM2_OR1_ITR1_RMP_Msk`, `TIM2_OR1_ITR1_RMP_Pos` |

## In C
```c
TIM2->OR1 |= TIM2_OR1_ITR1_RMP;    // set
TIM2->OR1 &= ~TIM2_OR1_ITR1_RMP;   // clear
if (TIM2->OR1 & TIM2_OR1_ITR1_RMP) { }  // test
```

## Related
- [[TIM2_OR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
