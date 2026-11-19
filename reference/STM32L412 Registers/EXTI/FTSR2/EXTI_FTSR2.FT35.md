---
tags: [reference, bitfield, stm32l412, exti]
status: stub
gen: b6c2f9994d00
---
# EXTI_FTSR2.FT35

**Falling trigger event configuration bit of line 35**

| | |
|---|---|
| Register | [[EXTI_FTSR2]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `EXTI_FTSR2_FT35`, `EXTI_FTSR2_FT35_Msk`, `EXTI_FTSR2_FT35_Pos` |

## In C
```c
EXTI->FTSR2 |= EXTI_FTSR2_FT35;    // set
EXTI->FTSR2 &= ~EXTI_FTSR2_FT35;   // clear
if (EXTI->FTSR2 & EXTI_FTSR2_FT35) { }  // test
```

## Related
- [[EXTI_FTSR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
