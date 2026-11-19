---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: f91014a58538
---
# EXTI_PR2.PIF35

**Pending interrupt flag on line 35**

| | |
|---|---|
| Register | [[EXTI_PR2]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_PR2_PIF35`, `EXTI_PR2_PIF35_Msk`, `EXTI_PR2_PIF35_Pos` |

## In C
```c
EXTI->PR2 |= EXTI_PR2_PIF35;    // set
EXTI->PR2 &= ~EXTI_PR2_PIF35;   // clear
if (EXTI->PR2 & EXTI_PR2_PIF35) { }  // test
```

## Related
- [[EXTI_PR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
