---
tags: [reference, register, stm32l412, crs]
status: stub
gen: 8a755f6109d5
---
# CRS_CR

**control register**

| | |
|---|---|
| Peripheral | [[STM32L412 CRS|CRS]] |
| Offset | `0x000` |
| Address | CRS: `0x40006000` |
| Reset value | `0x00002000` |
| Access | read-write |
| In C (CMSIS) | `CRS->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [13:8] | [[CRS_CR.TRIM|TRIM]] | read-write | HSI48 oscillator smooth trimming |
| [7] | [[CRS_CR.SWSYNC|SWSYNC]] | read-write | Generate software SYNC event |
| [6] | [[CRS_CR.AUTOTRIMEN|AUTOTRIMEN]] | read-write | Automatic trimming enable |
| [5] | [[CRS_CR.CEN|CEN]] | read-write | Frequency error counter enable |
| [3] | [[CRS_CR.ESYNCIE|ESYNCIE]] | read-write | Expected SYNC interrupt enable |
| [2] | [[CRS_CR.ERRIE|ERRIE]] | read-write | Synchronization or trimming error interrupt enable |
| [1] | [[CRS_CR.SYNCWARNIE|SYNCWARNIE]] | read-write | SYNC warning interrupt enable |
| [0] | [[CRS_CR.SYNCOKIE|SYNCOKIE]] | read-write | SYNC event OK interrupt enable |

## Driver functions that use it
[[LL_CRS_DisableAutoTrimming]], [[LL_CRS_DisableFreqErrorCounter]], [[LL_CRS_DisableIT_ERR]], [[LL_CRS_DisableIT_ESYNC]], [[LL_CRS_DisableIT_SYNCOK]], [[LL_CRS_DisableIT_SYNCWARN]], [[LL_CRS_EnableAutoTrimming]], [[LL_CRS_EnableFreqErrorCounter]], [[LL_CRS_EnableIT_ERR]], [[LL_CRS_EnableIT_ESYNC]], [[LL_CRS_EnableIT_SYNCOK]], [[LL_CRS_EnableIT_SYNCWARN]], [[LL_CRS_GenerateEvent_SWSYNC]], [[LL_CRS_GetHSI48SmoothTrimming]], [[LL_CRS_IsEnabledAutoTrimming]], [[LL_CRS_IsEnabledFreqErrorCounter]], [[LL_CRS_IsEnabledIT_ERR]], [[LL_CRS_IsEnabledIT_ESYNC]], [[LL_CRS_IsEnabledIT_SYNCOK]], [[LL_CRS_IsEnabledIT_SYNCWARN]], [[LL_CRS_SetHSI48SmoothTrimming]]

## Related
- [[STM32L412 CRS]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
