---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 860b6291e960
---
# CRS_ISR.SYNCOKF

**SYNC event OK flag**

| | |
|---|---|
| Register | [[CRS_ISR]] |
| Bits | `[0]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ISR_SYNCOKF`, `CRS_ISR_SYNCOKF_Msk`, `CRS_ISR_SYNCOKF_Pos` |

## In C
```c
CRS->ISR |= CRS_ISR_SYNCOKF;    // set
CRS->ISR &= ~CRS_ISR_SYNCOKF;   // clear
if (CRS->ISR & CRS_ISR_SYNCOKF) { }  // test
```

## Driver functions that use it
[[LL_CRS_IsActiveFlag_SYNCOK]]

## Related
- [[CRS_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
