---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: af4482d19ecc
---
# LPTIM1_ICR.ARRMCF

**Autoreload match Clear Flag**

| | |
|---|---|
| Register | [[LPTIM1_ICR]] |
| Bits | `[1]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ICR_ARRMCF`, `LPTIM_ICR_ARRMCF_Msk`, `LPTIM_ICR_ARRMCF_Pos` |

## In C
```c
LPTIM1->ICR |= LPTIM_ICR_ARRMCF;    // set
LPTIM1->ICR &= ~LPTIM_ICR_ARRMCF;   // clear
if (LPTIM1->ICR & LPTIM_ICR_ARRMCF) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_ClearFlag_ARRM]]

## Related
- [[LPTIM1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
