---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 99755bf64979
---
# CRS_ISR.FECAP

**Frequency error capture**

| | |
|---|---|
| Register | [[CRS_ISR]] |
| Bits | `[31:16]` (16 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ISR_FECAP`, `CRS_ISR_FECAP_Msk`, `CRS_ISR_FECAP_Pos` |

## In C
```c
uint32_t v = (CRS->ISR & CRS_ISR_FECAP_Msk) >> CRS_ISR_FECAP_Pos;  // read
CRS->ISR = (CRS->ISR & ~CRS_ISR_FECAP_Msk) | (new_value << CRS_ISR_FECAP_Pos);  // write
```

## Driver functions that use it
[[LL_CRS_GetFreqErrorCapture]]

## Related
- [[CRS_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
