---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: 74f61af385d2
---
# EXTI_SWIER2.SWI38

**Software interrupt on line 38**

| | |
|---|---|
| Register | [[EXTI_SWIER2]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_SWIER2_SWI38`, `EXTI_SWIER2_SWI38_Msk`, `EXTI_SWIER2_SWI38_Pos` |

## In C
```c
EXTI->SWIER2 |= EXTI_SWIER2_SWI38;    // set
EXTI->SWIER2 &= ~EXTI_SWIER2_SWI38;   // clear
if (EXTI->SWIER2 & EXTI_SWIER2_SWI38) { }  // test
```

## Related
- [[EXTI_SWIER2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
