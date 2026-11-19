---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 746b1a9c8228
---
# TIM1_OR3.BK2INE

**BRK2 BKIN input enable**

| | |
|---|---|
| Register | [[TIM1_OR3]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `TIM1_OR3_BK2INE`, `TIM1_OR3_BK2INE_Msk`, `TIM1_OR3_BK2INE_Pos` |

## In C
```c
TIM1->OR3 |= TIM1_OR3_BK2INE;    // set
TIM1->OR3 &= ~TIM1_OR3_BK2INE;   // clear
if (TIM1->OR3 & TIM1_OR3_BK2INE) { }  // test
```

## Related
- [[TIM1_OR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
