---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 1674784273e8
---
# TIM6_DIER.UIE

**Update interrupt enable**

| | |
|---|---|
| Register | [[TIM6_DIER]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_UIE`, `TIM_DIER_UIE_Msk`, `TIM_DIER_UIE_Pos` |

## In C
```c
TIM6->DIER |= TIM_DIER_UIE;    // set
TIM6->DIER &= ~TIM_DIER_UIE;   // clear
if (TIM6->DIER & TIM_DIER_UIE) { }  // test
```

## Related
- [[TIM6_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
