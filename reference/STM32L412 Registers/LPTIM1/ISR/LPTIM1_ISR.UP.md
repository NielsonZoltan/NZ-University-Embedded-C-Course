---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: fd85f12fa648
---
# LPTIM1_ISR.UP

**Counter direction change down to up**

| | |
|---|---|
| Register | [[LPTIM1_ISR]] |
| Bits | `[5]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ISR_UP`, `LPTIM_ISR_UP_Msk`, `LPTIM_ISR_UP_Pos` |

## In C
```c
LPTIM1->ISR |= LPTIM_ISR_UP;    // set
LPTIM1->ISR &= ~LPTIM_ISR_UP;   // clear
if (LPTIM1->ISR & LPTIM_ISR_UP) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_IsActiveFlag_UP]]

## Related
- [[LPTIM1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
