---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: a0791f294832
---
# CRS_ISR.SYNCMISS

**SYNC missed**

| | |
|---|---|
| Register | [[CRS_ISR]] |
| Bits | `[9]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ISR_SYNCMISS`, `CRS_ISR_SYNCMISS_Msk`, `CRS_ISR_SYNCMISS_Pos` |

## In C
```c
CRS->ISR |= CRS_ISR_SYNCMISS;    // set
CRS->ISR &= ~CRS_ISR_SYNCMISS;   // clear
if (CRS->ISR & CRS_ISR_SYNCMISS) { }  // test
```

## Driver functions that use it
[[LL_CRS_IsActiveFlag_SYNCMISS]]

## Related
- [[CRS_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
