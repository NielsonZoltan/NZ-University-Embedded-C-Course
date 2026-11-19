---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 776eae2667cb
---
# LPTIM1_ISR.DOWN

**Counter direction change up to down**

| | |
|---|---|
| Register | [[LPTIM1_ISR]] |
| Bits | `[6]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ISR_DOWN`, `LPTIM_ISR_DOWN_Msk`, `LPTIM_ISR_DOWN_Pos` |

## In C
```c
LPTIM1->ISR |= LPTIM_ISR_DOWN;    // set
LPTIM1->ISR &= ~LPTIM_ISR_DOWN;   // clear
if (LPTIM1->ISR & LPTIM_ISR_DOWN) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_IsActiveFlag_DOWN]]

## Related
- [[LPTIM1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
