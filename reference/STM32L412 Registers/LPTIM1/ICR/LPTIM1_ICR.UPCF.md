---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: df99dc977fd4
---
# LPTIM1_ICR.UPCF

**Direction change to UP Clear Flag**

| | |
|---|---|
| Register | [[LPTIM1_ICR]] |
| Bits | `[5]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ICR_UPCF`, `LPTIM_ICR_UPCF_Msk`, `LPTIM_ICR_UPCF_Pos` |

## In C
```c
LPTIM1->ICR |= LPTIM_ICR_UPCF;    // set
LPTIM1->ICR &= ~LPTIM_ICR_UPCF;   // clear
if (LPTIM1->ICR & LPTIM_ICR_UPCF) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_ClearFlag_UP]]

## Related
- [[LPTIM1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
