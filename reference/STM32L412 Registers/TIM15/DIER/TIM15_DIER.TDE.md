---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 1f8ced331a7e
---
# TIM15_DIER.TDE

**Trigger DMA request enable**

| | |
|---|---|
| Register | [[TIM15_DIER]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_TDE`, `TIM_DIER_TDE_Msk`, `TIM_DIER_TDE_Pos` |

## In C
```c
TIM15->DIER |= TIM_DIER_TDE;    // set
TIM15->DIER &= ~TIM_DIER_TDE;   // clear
if (TIM15->DIER & TIM_DIER_TDE) { }  // test
```

## Related
- [[TIM15_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
