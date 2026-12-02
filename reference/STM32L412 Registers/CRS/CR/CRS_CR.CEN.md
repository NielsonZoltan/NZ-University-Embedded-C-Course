---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 21dd40793922
---
# CRS_CR.CEN

**Frequency error counter enable**

| | |
|---|---|
| Register | [[CRS_CR]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CR_CEN`, `CRS_CR_CEN_Msk`, `CRS_CR_CEN_Pos` |

## In C
```c
CRS->CR |= CRS_CR_CEN;    // set
CRS->CR &= ~CRS_CR_CEN;   // clear
if (CRS->CR & CRS_CR_CEN) { }  // test
```

## Driver functions that use it
[[LL_CRS_DisableFreqErrorCounter]], [[LL_CRS_EnableFreqErrorCounter]], [[LL_CRS_IsEnabledFreqErrorCounter]]

## Related
- [[CRS_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
