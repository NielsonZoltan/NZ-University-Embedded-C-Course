---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: e4a4b50b6a34
---
# EXTI_SWIER2.SWI37

**Software interrupt on line 37**

| | |
|---|---|
| Register | [[EXTI_SWIER2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_SWIER2_SWI37`, `EXTI_SWIER2_SWI37_Msk`, `EXTI_SWIER2_SWI37_Pos` |

## In C
```c
EXTI->SWIER2 |= EXTI_SWIER2_SWI37;    // set
EXTI->SWIER2 &= ~EXTI_SWIER2_SWI37;   // clear
if (EXTI->SWIER2 & EXTI_SWIER2_SWI37) { }  // test
```

## Related
- [[EXTI_SWIER2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
