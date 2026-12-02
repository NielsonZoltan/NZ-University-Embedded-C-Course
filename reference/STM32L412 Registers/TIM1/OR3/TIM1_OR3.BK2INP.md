---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: a4e9cf966c7b
---
# TIM1_OR3.BK2INP

**BRK2 BKIN input polarity**

| | |
|---|---|
| Register | [[TIM1_OR3]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR3_BK2INP`, `TIM1_OR3_BK2INP_Msk`, `TIM1_OR3_BK2INP_Pos` |

## In C
```c
TIM1->OR3 |= TIM1_OR3_BK2INP;    // set
TIM1->OR3 &= ~TIM1_OR3_BK2INP;   // clear
if (TIM1->OR3 & TIM1_OR3_BK2INP) { }  // test
```

## Related
- [[TIM1_OR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
