---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3513248705e4
---
# TIM15_OR2.BKINE

**BRK BKIN input enable**

| | |
|---|---|
| Register | [[TIM15_OR2]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `TIM15_OR2_BKINE`, `TIM15_OR2_BKINE_Msk`, `TIM15_OR2_BKINE_Pos` |

## In C
```c
TIM15->OR2 |= TIM15_OR2_BKINE;    // set
TIM15->OR2 &= ~TIM15_OR2_BKINE;   // clear
if (TIM15->OR2 & TIM15_OR2_BKINE) { }  // test
```

## Related
- [[TIM15_OR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
