---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 2bddc15bef0a
---
# TIM1_OR3.BK2CMP1P

**BRK2 COMP1 input polarity**

| | |
|---|---|
| Register | [[TIM1_OR3]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR3_BK2CMP1P`, `TIM1_OR3_BK2CMP1P_Msk`, `TIM1_OR3_BK2CMP1P_Pos` |

## In C
```c
TIM1->OR3 |= TIM1_OR3_BK2CMP1P;    // set
TIM1->OR3 &= ~TIM1_OR3_BK2CMP1P;   // clear
if (TIM1->OR3 & TIM1_OR3_BK2CMP1P) { }  // test
```

## Related
- [[TIM1_OR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
