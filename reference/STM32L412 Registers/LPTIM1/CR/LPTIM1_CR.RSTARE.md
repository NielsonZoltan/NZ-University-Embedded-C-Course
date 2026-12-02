---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: ae9dc204b606
---
# LPTIM1_CR.RSTARE

**RSTARE**

| | |
|---|---|
| Register | [[LPTIM1_CR]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CR_RSTARE`, `LPTIM_CR_RSTARE_Msk`, `LPTIM_CR_RSTARE_Pos` |

## In C
```c
LPTIM1->CR |= LPTIM_CR_RSTARE;    // set
LPTIM1->CR &= ~LPTIM_CR_RSTARE;   // clear
if (LPTIM1->CR & LPTIM_CR_RSTARE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableResetAfterRead]], [[LL_LPTIM_EnableResetAfterRead]], [[LL_LPTIM_IsEnabledResetAfterRead]]

## Related
- [[LPTIM1_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
