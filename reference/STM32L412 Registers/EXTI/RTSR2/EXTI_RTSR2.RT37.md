---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: 06c72b2cd4e3
---
# EXTI_RTSR2.RT37

**Rising trigger event configuration bit of line 37**

| | |
|---|---|
| Register | [[EXTI_RTSR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_RTSR2_RT37`, `EXTI_RTSR2_RT37_Msk`, `EXTI_RTSR2_RT37_Pos` |

## In C
```c
EXTI->RTSR2 |= EXTI_RTSR2_RT37;    // set
EXTI->RTSR2 &= ~EXTI_RTSR2_RT37;   // clear
if (EXTI->RTSR2 & EXTI_RTSR2_RT37) { }  // test
```

## Related
- [[EXTI_RTSR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
