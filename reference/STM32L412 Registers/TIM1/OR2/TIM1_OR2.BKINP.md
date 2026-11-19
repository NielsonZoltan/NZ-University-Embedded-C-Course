---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: e37b51e79870
---
# TIM1_OR2.BKINP

**BRK BKIN input polarity**

| | |
|---|---|
| Register | [[TIM1_OR2]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR2_BKINP`, `TIM1_OR2_BKINP_Msk`, `TIM1_OR2_BKINP_Pos` |

## In C
```c
TIM1->OR2 |= TIM1_OR2_BKINP;    // set
TIM1->OR2 &= ~TIM1_OR2_BKINP;   // clear
if (TIM1->OR2 & TIM1_OR2_BKINP) { }  // test
```

## Related
- [[TIM1_OR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
