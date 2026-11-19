---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 252fb33b7522
---
# TIM1_OR2.BKCMP2E

**BRK COMP2 enable**

| | |
|---|---|
| Register | [[TIM1_OR2]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR2_BKCMP2E`, `TIM1_OR2_BKCMP2E_Msk`, `TIM1_OR2_BKCMP2E_Pos` |

## In C
```c
TIM1->OR2 |= TIM1_OR2_BKCMP2E;    // set
TIM1->OR2 &= ~TIM1_OR2_BKCMP2E;   // clear
if (TIM1->OR2 & TIM1_OR2_BKCMP2E) { }  // test
```

## Related
- [[TIM1_OR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
