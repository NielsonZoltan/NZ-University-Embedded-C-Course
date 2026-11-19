---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 30dd8906ce87
---
# LPTIM1_ISR.ARROK

**Autoreload register update OK**

| | |
|---|---|
| Register | [[LPTIM1_ISR]] |
| Bits | `[4]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ISR_ARROK`, `LPTIM_ISR_ARROK_Msk`, `LPTIM_ISR_ARROK_Pos` |

## In C
```c
LPTIM1->ISR |= LPTIM_ISR_ARROK;    // set
LPTIM1->ISR &= ~LPTIM_ISR_ARROK;   // clear
if (LPTIM1->ISR & LPTIM_ISR_ARROK) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_IsActiveFlag_ARROK]]

## Related
- [[LPTIM1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
