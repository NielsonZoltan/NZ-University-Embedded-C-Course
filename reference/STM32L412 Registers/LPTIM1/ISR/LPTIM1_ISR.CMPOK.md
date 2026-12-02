---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 58eb63ad7bf7
---
# LPTIM1_ISR.CMPOK

**Compare register update OK**

| | |
|---|---|
| Register | [[LPTIM1_ISR]] |
| Bits | `[3]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ISR_CMPOK`, `LPTIM_ISR_CMPOK_Msk`, `LPTIM_ISR_CMPOK_Pos` |

## In C
```c
LPTIM1->ISR |= LPTIM_ISR_CMPOK;    // set
LPTIM1->ISR &= ~LPTIM_ISR_CMPOK;   // clear
if (LPTIM1->ISR & LPTIM_ISR_CMPOK) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_IsActiveFlag_CMPOK]]

## Related
- [[LPTIM1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
