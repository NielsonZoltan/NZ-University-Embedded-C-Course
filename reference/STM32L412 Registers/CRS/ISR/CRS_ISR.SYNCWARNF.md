---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 9412f4c16293
---
# CRS_ISR.SYNCWARNF

**SYNC warning flag**

| | |
|---|---|
| Register | [[CRS_ISR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ISR_SYNCWARNF`, `CRS_ISR_SYNCWARNF_Msk`, `CRS_ISR_SYNCWARNF_Pos` |

## In C
```c
CRS->ISR |= CRS_ISR_SYNCWARNF;    // set
CRS->ISR &= ~CRS_ISR_SYNCWARNF;   // clear
if (CRS->ISR & CRS_ISR_SYNCWARNF) { }  // test
```

## Driver functions that use it
[[LL_CRS_IsActiveFlag_SYNCWARN]]

## Related
- [[CRS_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
