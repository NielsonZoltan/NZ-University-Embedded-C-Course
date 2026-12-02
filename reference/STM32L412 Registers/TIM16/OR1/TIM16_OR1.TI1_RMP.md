---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 87643c2797ec
---
# TIM16_OR1.TI1_RMP

**Input capture 1 remap**

| | |
|---|---|
| Register | [[TIM16_OR1]] |
| Bits | `[1:0]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM16_OR1_TI1_RMP`, `TIM16_OR1_TI1_RMP_Msk`, `TIM16_OR1_TI1_RMP_Pos` |

## In C
```c
uint32_t v = (TIM16->OR1 & TIM16_OR1_TI1_RMP_Msk) >> TIM16_OR1_TI1_RMP_Pos;  // read
TIM16->OR1 = (TIM16->OR1 & ~TIM16_OR1_TI1_RMP_Msk) | (new_value << TIM16_OR1_TI1_RMP_Pos);  // write
```

## Related
- [[TIM16_OR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
