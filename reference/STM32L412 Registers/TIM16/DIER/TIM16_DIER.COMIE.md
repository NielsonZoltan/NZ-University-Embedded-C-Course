---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: dc22e15b6be2
---
# TIM16_DIER.COMIE

**COM interrupt enable**

| | |
|---|---|
| Register | [[TIM16_DIER]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_COMIE`, `TIM_DIER_COMIE_Msk`, `TIM_DIER_COMIE_Pos` |

## In C
```c
TIM16->DIER |= TIM_DIER_COMIE;    // set
TIM16->DIER &= ~TIM_DIER_COMIE;   // clear
if (TIM16->DIER & TIM_DIER_COMIE) { }  // test
```

## Related
- [[TIM16_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
