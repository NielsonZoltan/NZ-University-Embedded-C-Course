---
tags: [reference, register, stm32l412, crs]
status: stub
gen: 4bde45d6c4ae
---
# CRS_ISR

**interrupt and status register**

| | |
|---|---|
| Peripheral | [[STM32L412 CRS|CRS]] |
| Offset | `0x008` |
| Address | CRS: `0x40006008` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `CRS->ISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[CRS_ISR.FECAP|FECAP]] | read-only | Frequency error capture |
| [15] | [[CRS_ISR.FEDIR|FEDIR]] | read-only | Frequency error direction |
| [10] | [[CRS_ISR.TRIMOVF|TRIMOVF]] | read-only | Trimming overflow or underflow |
| [9] | [[CRS_ISR.SYNCMISS|SYNCMISS]] | read-only | SYNC missed |
| [8] | [[CRS_ISR.SYNCERR|SYNCERR]] | read-only | SYNC error |
| [3] | [[CRS_ISR.ESYNCF|ESYNCF]] | read-only | Expected SYNC flag |
| [2] | [[CRS_ISR.ERRF|ERRF]] | read-only | Error flag |
| [1] | [[CRS_ISR.SYNCWARNF|SYNCWARNF]] | read-only | SYNC warning flag |
| [0] | [[CRS_ISR.SYNCOKF|SYNCOKF]] | read-only | SYNC event OK flag |

## Driver functions that use it
[[LL_CRS_GetFreqErrorCapture]], [[LL_CRS_GetFreqErrorDirection]], [[LL_CRS_IsActiveFlag_ERR]], [[LL_CRS_IsActiveFlag_ESYNC]], [[LL_CRS_IsActiveFlag_SYNCERR]], [[LL_CRS_IsActiveFlag_SYNCMISS]], [[LL_CRS_IsActiveFlag_SYNCOK]], [[LL_CRS_IsActiveFlag_SYNCWARN]], [[LL_CRS_IsActiveFlag_TRIMOVF]]

## Related
- [[STM32L412 CRS]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
