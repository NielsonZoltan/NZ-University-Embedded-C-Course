---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 7bbd51b688db
---
# TIM2_OR1.TI4_RMP

**Input Capture 4 remap**

| | |
|---|---|
| Register | [[TIM2_OR1]] |
| Bits | `[3:2]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM2_OR1_TI4_RMP`, `TIM2_OR1_TI4_RMP_Msk`, `TIM2_OR1_TI4_RMP_Pos` |

## In C
```c
uint32_t v = (TIM2->OR1 & TIM2_OR1_TI4_RMP_Msk) >> TIM2_OR1_TI4_RMP_Pos;  // read
TIM2->OR1 = (TIM2->OR1 & ~TIM2_OR1_TI4_RMP_Msk) | (new_value << TIM2_OR1_TI4_RMP_Pos);  // write
```

## Related
- [[TIM2_OR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
