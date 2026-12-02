---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: 753ffae44c2a
---
# EXTI_RTSR2.RT35

**Rising trigger event configuration bit of line 35**

| | |
|---|---|
| Register | [[EXTI_RTSR2]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_RTSR2_RT35`, `EXTI_RTSR2_RT35_Msk`, `EXTI_RTSR2_RT35_Pos` |

## In C
```c
EXTI->RTSR2 |= EXTI_RTSR2_RT35;    // set
EXTI->RTSR2 &= ~EXTI_RTSR2_RT35;   // clear
if (EXTI->RTSR2 & EXTI_RTSR2_RT35) { }  // test
```

## Related
- [[EXTI_RTSR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
