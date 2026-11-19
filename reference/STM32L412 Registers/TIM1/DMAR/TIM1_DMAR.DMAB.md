---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: f7a654f75fd6
---
# TIM1_DMAR.DMAB

**DMA register for burst accesses**

| | |
|---|---|
| Register | [[TIM1_DMAR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DMAR_DMAB`, `TIM_DMAR_DMAB_Msk`, `TIM_DMAR_DMAB_Pos` |

## In C
```c
uint32_t v = (TIM1->DMAR & TIM_DMAR_DMAB_Msk) >> TIM_DMAR_DMAB_Pos;  // read
TIM1->DMAR = (TIM1->DMAR & ~TIM_DMAR_DMAB_Msk) | (new_value << TIM_DMAR_DMAB_Pos);  // write
```

## Related
- [[TIM1_DMAR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
