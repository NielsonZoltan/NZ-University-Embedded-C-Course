---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: e4e4c898dbe8
---
# EXTI_RTSR2.RT38

**Rising trigger event configuration bit of line 38**

| | |
|---|---|
| Register | [[EXTI_RTSR2]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_RTSR2_RT38`, `EXTI_RTSR2_RT38_Msk`, `EXTI_RTSR2_RT38_Pos` |

## In C
```c
EXTI->RTSR2 |= EXTI_RTSR2_RT38;    // set
EXTI->RTSR2 &= ~EXTI_RTSR2_RT38;   // clear
if (EXTI->RTSR2 & EXTI_RTSR2_RT38) { }  // test
```

## Related
- [[EXTI_RTSR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
