---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 4578e0b1031d
---
# TIM1_OR2.BKCMP1E

**BRK COMP1 enable**

| | |
|---|---|
| Register | [[TIM1_OR2]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR2_BKCMP1E`, `TIM1_OR2_BKCMP1E_Msk`, `TIM1_OR2_BKCMP1E_Pos` |

## In C
```c
TIM1->OR2 |= TIM1_OR2_BKCMP1E;    // set
TIM1->OR2 &= ~TIM1_OR2_BKCMP1E;   // clear
if (TIM1->OR2 & TIM1_OR2_BKCMP1E) { }  // test
```

## Related
- [[TIM1_OR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
