---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: f7359ccb6237
---
# CRS_CR.TRIM

**HSI48 oscillator smooth trimming**

| | |
|---|---|
| Register | [[CRS_CR]] |
| Bits | `[13:8]` (6 bits) |
| Access | read-write |
| Reset value | `32` (`0x20`) |
| CMSIS macros | `CRS_CR_TRIM`, `CRS_CR_TRIM_Msk`, `CRS_CR_TRIM_Pos` |

## In C
```c
uint32_t v = (CRS->CR & CRS_CR_TRIM_Msk) >> CRS_CR_TRIM_Pos;  // read
CRS->CR = (CRS->CR & ~CRS_CR_TRIM_Msk) | (new_value << CRS_CR_TRIM_Pos);  // write
```

## Driver functions that use it
[[LL_CRS_GetHSI48SmoothTrimming]], [[LL_CRS_SetHSI48SmoothTrimming]]

## Related
- [[CRS_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
