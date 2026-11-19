---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: d05f82b3ab1c
---
# CRS_ISR.ERRF

**Error flag**

| | |
|---|---|
| Register | [[CRS_ISR]] |
| Bits | `[2]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ISR_ERRF`, `CRS_ISR_ERRF_Msk`, `CRS_ISR_ERRF_Pos` |

## In C
```c
CRS->ISR |= CRS_ISR_ERRF;    // set
CRS->ISR &= ~CRS_ISR_ERRF;   // clear
if (CRS->ISR & CRS_ISR_ERRF) { }  // test
```

## Driver functions that use it
[[LL_CRS_IsActiveFlag_ERR]]

## Related
- [[CRS_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
