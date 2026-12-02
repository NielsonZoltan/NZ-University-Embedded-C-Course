---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: f947ab0f78ea
---
# EXTI_FTSR2.FT37

**Falling trigger event configuration bit of line 37**

| | |
|---|---|
| Register | [[EXTI_FTSR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_FTSR2_FT37`, `EXTI_FTSR2_FT37_Msk`, `EXTI_FTSR2_FT37_Pos` |

## In C
```c
EXTI->FTSR2 |= EXTI_FTSR2_FT37;    // set
EXTI->FTSR2 &= ~EXTI_FTSR2_FT37;   // clear
if (EXTI->FTSR2 & EXTI_FTSR2_FT37) { }  // test
```

## Related
- [[EXTI_FTSR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
