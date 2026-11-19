---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 5fec30eb49fe
---
# TIM1_CR2.MMS

**Master mode selection**

| | |
|---|---|
| Register | [[TIM1_CR2]] |
| Bits | `[6:4]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_MMS`, `TIM_CR2_MMS_Msk`, `TIM_CR2_MMS_Pos` |

## In C
```c
uint32_t v = (TIM1->CR2 & TIM_CR2_MMS_Msk) >> TIM_CR2_MMS_Pos;  // read
TIM1->CR2 = (TIM1->CR2 & ~TIM_CR2_MMS_Msk) | (new_value << TIM_CR2_MMS_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_SetTriggerOutput]]

## Related
- [[TIM1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
