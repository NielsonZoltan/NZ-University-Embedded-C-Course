---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 24dd6bcfa9fb
---
# TIM1_OR3.BK2CMP2P

**BRK2 COMP2 input polarity**

| | |
|---|---|
| Register | [[TIM1_OR3]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR3_BK2CMP2P`, `TIM1_OR3_BK2CMP2P_Msk`, `TIM1_OR3_BK2CMP2P_Pos` |

## In C
```c
TIM1->OR3 |= TIM1_OR3_BK2CMP2P;    // set
TIM1->OR3 &= ~TIM1_OR3_BK2CMP2P;   // clear
if (TIM1->OR3 & TIM1_OR3_BK2CMP2P) { }  // test
```

## Driver functions that use it
[[LL_TIM_SetBreakInputSourcePolarity]]

## Related
- [[TIM1_OR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
