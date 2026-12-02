---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: 6d0c8544db36
---
# EXTI_FTSR2.FT38

**Falling trigger event configuration bit of line 38**

| | |
|---|---|
| Register | [[EXTI_FTSR2]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_FTSR2_FT38`, `EXTI_FTSR2_FT38_Msk`, `EXTI_FTSR2_FT38_Pos` |

## In C
```c
EXTI->FTSR2 |= EXTI_FTSR2_FT38;    // set
EXTI->FTSR2 &= ~EXTI_FTSR2_FT38;   // clear
if (EXTI->FTSR2 & EXTI_FTSR2_FT38) { }  // test
```

## Related
- [[EXTI_FTSR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
