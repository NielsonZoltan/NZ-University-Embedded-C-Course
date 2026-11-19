---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: c5248eb609e8
---
# TIM1_RCR.REP

**Repetition counter value**

| | |
|---|---|
| Register | [[TIM1_RCR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_RCR_REP`, `TIM_RCR_REP_Msk`, `TIM_RCR_REP_Pos` |

## In C
```c
uint32_t v = (TIM1->RCR & TIM_RCR_REP_Msk) >> TIM_RCR_REP_Pos;  // read
TIM1->RCR = (TIM1->RCR & ~TIM_RCR_REP_Msk) | (new_value << TIM_RCR_REP_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_GetRepetitionCounter]], [[LL_TIM_SetRepetitionCounter]]

## Related
- [[TIM1_RCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
