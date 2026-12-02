---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 768dd26ff024
---
# TIM15_BDTR.DTG

**Dead-time generator setup**

| | |
|---|---|
| Register | [[TIM15_BDTR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_DTG`, `TIM_BDTR_DTG_Msk`, `TIM_BDTR_DTG_Pos` |

## In C
```c
uint32_t v = (TIM15->BDTR & TIM_BDTR_DTG_Msk) >> TIM_BDTR_DTG_Pos;  // read
TIM15->BDTR = (TIM15->BDTR & ~TIM_BDTR_DTG_Msk) | (new_value << TIM_BDTR_DTG_Pos);  // write
```

## Related
- [[TIM15_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
