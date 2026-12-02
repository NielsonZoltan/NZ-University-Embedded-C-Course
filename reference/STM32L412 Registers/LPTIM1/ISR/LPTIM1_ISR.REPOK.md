---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 3902917a0621
---
# LPTIM1_ISR.REPOK

**REPOK**

| | |
|---|---|
| Register | [[LPTIM1_ISR]] |
| Bits | `[8]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ISR_REPOK`, `LPTIM_ISR_REPOK_Msk`, `LPTIM_ISR_REPOK_Pos` |

## In C
```c
LPTIM1->ISR |= LPTIM_ISR_REPOK;    // set
LPTIM1->ISR &= ~LPTIM_ISR_REPOK;   // clear
if (LPTIM1->ISR & LPTIM_ISR_REPOK) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_IsActiveFlag_REPOK]]

## Related
- [[LPTIM1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
