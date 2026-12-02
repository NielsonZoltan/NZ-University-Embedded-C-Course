---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 07069c183044
---
# LPTIM1_ICR.DOWNCF

**Direction change to down Clear Flag**

| | |
|---|---|
| Register | [[LPTIM1_ICR]] |
| Bits | `[6]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ICR_DOWNCF`, `LPTIM_ICR_DOWNCF_Msk`, `LPTIM_ICR_DOWNCF_Pos` |

## In C
```c
LPTIM1->ICR |= LPTIM_ICR_DOWNCF;    // set
LPTIM1->ICR &= ~LPTIM_ICR_DOWNCF;   // clear
if (LPTIM1->ICR & LPTIM_ICR_DOWNCF) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_ClearFlag_DOWN]]

## Related
- [[LPTIM1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
