---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3199e11b5f3d
---
# TIM15_OR1.TI1_RMP

**Input capture 1 remap**

| | |
|---|---|
| Register | [[TIM15_OR1]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM15_OR1_TI1_RMP`, `TIM15_OR1_TI1_RMP_Msk`, `TIM15_OR1_TI1_RMP_Pos` |

## In C
```c
TIM15->OR1 |= TIM15_OR1_TI1_RMP;    // set
TIM15->OR1 &= ~TIM15_OR1_TI1_RMP;   // clear
if (TIM15->OR1 & TIM15_OR1_TI1_RMP) { }  // test
```

## Related
- [[TIM15_OR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
