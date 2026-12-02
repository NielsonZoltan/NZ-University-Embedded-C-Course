---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 14b303a8bdaa
---
# TIM15_DIER.CC1IE

**Capture/Compare 1 interrupt enable**

| | |
|---|---|
| Register | [[TIM15_DIER]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC1IE`, `TIM_DIER_CC1IE_Msk`, `TIM_DIER_CC1IE_Pos` |

## In C
```c
TIM15->DIER |= TIM_DIER_CC1IE;    // set
TIM15->DIER &= ~TIM_DIER_CC1IE;   // clear
if (TIM15->DIER & TIM_DIER_CC1IE) { }  // test
```

## Related
- [[TIM15_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
