---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: dc42bf1c10ae
---
# TIM2_DIER.TIE

**Trigger interrupt enable**

| | |
|---|---|
| Register | [[TIM2_DIER]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_TIE`, `TIM_DIER_TIE_Msk`, `TIM_DIER_TIE_Pos` |

## In C
```c
TIM2->DIER |= TIM_DIER_TIE;    // set
TIM2->DIER &= ~TIM_DIER_TIE;   // clear
if (TIM2->DIER & TIM_DIER_TIE) { }  // test
```

## Related
- [[TIM2_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
