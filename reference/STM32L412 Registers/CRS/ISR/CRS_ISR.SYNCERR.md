---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 0b24767b4130
---
# CRS_ISR.SYNCERR

**SYNC error**

| | |
|---|---|
| Register | [[CRS_ISR]] |
| Bits | `[8]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ISR_SYNCERR`, `CRS_ISR_SYNCERR_Msk`, `CRS_ISR_SYNCERR_Pos` |

## In C
```c
CRS->ISR |= CRS_ISR_SYNCERR;    // set
CRS->ISR &= ~CRS_ISR_SYNCERR;   // clear
if (CRS->ISR & CRS_ISR_SYNCERR) { }  // test
```

## Driver functions that use it
[[LL_CRS_IsActiveFlag_SYNCERR]]

## Related
- [[CRS_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
