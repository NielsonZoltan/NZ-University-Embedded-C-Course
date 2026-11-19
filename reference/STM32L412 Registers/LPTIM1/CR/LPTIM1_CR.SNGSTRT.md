---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: cd162e1454a3
---
# LPTIM1_CR.SNGSTRT

**LPTIM start in single mode**

| | |
|---|---|
| Register | [[LPTIM1_CR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CR_SNGSTRT`, `LPTIM_CR_SNGSTRT_Msk`, `LPTIM_CR_SNGSTRT_Pos` |

## In C
```c
LPTIM1->CR |= LPTIM_CR_SNGSTRT;    // set
LPTIM1->CR &= ~LPTIM_CR_SNGSTRT;   // clear
if (LPTIM1->CR & LPTIM_CR_SNGSTRT) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_StartCounter]]

## Related
- [[LPTIM1_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
