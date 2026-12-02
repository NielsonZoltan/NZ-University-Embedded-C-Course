---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 8f043bad46c8
---
# TIM1_BDTR.BK2P

**Break 2 polarity**

| | |
|---|---|
| Register | [[TIM1_BDTR]] |
| Bits | `[25]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_BK2P`, `TIM_BDTR_BK2P_Msk`, `TIM_BDTR_BK2P_Pos` |

## In C
```c
TIM1->BDTR |= TIM_BDTR_BK2P;    // set
TIM1->BDTR &= ~TIM_BDTR_BK2P;   // clear
if (TIM1->BDTR & TIM_BDTR_BK2P) { }  // test
```

## Related
- [[TIM1_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
