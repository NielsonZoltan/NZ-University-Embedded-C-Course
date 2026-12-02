---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: 1ac8f0102fee
---
# EXTI_PR2.PIF37

**Pending interrupt flag on line 37**

| | |
|---|---|
| Register | [[EXTI_PR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_PR2_PIF37`, `EXTI_PR2_PIF37_Msk`, `EXTI_PR2_PIF37_Pos` |

## In C
```c
EXTI->PR2 |= EXTI_PR2_PIF37;    // set
EXTI->PR2 &= ~EXTI_PR2_PIF37;   // clear
if (EXTI->PR2 & EXTI_PR2_PIF37) { }  // test
```

## Related
- [[EXTI_PR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
