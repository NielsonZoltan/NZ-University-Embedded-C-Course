---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 1575b98e1adf
---
# TIM1_OR2.BKCMP1P

**BRK COMP1 input polarity**

| | |
|---|---|
| Register | [[TIM1_OR2]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR2_BKCMP1P`, `TIM1_OR2_BKCMP1P_Msk`, `TIM1_OR2_BKCMP1P_Pos` |

## In C
```c
TIM1->OR2 |= TIM1_OR2_BKCMP1P;    // set
TIM1->OR2 &= ~TIM1_OR2_BKCMP1P;   // clear
if (TIM1->OR2 & TIM1_OR2_BKCMP1P) { }  // test
```

## Related
- [[TIM1_OR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
