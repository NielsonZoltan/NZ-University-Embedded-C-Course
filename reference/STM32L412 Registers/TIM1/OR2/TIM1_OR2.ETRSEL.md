---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: c2d90a140c97
---
# TIM1_OR2.ETRSEL

**ETR source selection**

| | |
|---|---|
| Register | [[TIM1_OR2]] |
| Bits | `[16:14]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR2_ETRSEL`, `TIM1_OR2_ETRSEL_Msk`, `TIM1_OR2_ETRSEL_Pos` |

## In C
```c
uint32_t v = (TIM1->OR2 & TIM1_OR2_ETRSEL_Msk) >> TIM1_OR2_ETRSEL_Pos;  // read
TIM1->OR2 = (TIM1->OR2 & ~TIM1_OR2_ETRSEL_Msk) | (new_value << TIM1_OR2_ETRSEL_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_SetETRSource]]

## Related
- [[TIM1_OR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
