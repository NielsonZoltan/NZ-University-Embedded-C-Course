---
tags: [reference, register, stm32l412, crs]
status: stub
gen: 252c005f89f1
---
# CRS_ICR

**interrupt flag clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 CRS|CRS]] |
| Offset | `0x00C` |
| Address | CRS: `0x4000600C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `CRS->ICR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [3] | [[CRS_ICR.ESYNCC|ESYNCC]] | read-write | Expected SYNC clear flag |
| [2] | [[CRS_ICR.ERRC|ERRC]] | read-write | Error clear flag |
| [1] | [[CRS_ICR.SYNCWARNC|SYNCWARNC]] | read-write | SYNC warning clear flag |
| [0] | [[CRS_ICR.SYNCOKC|SYNCOKC]] | read-write | SYNC event OK clear flag |

## Driver functions that use it
[[LL_CRS_ClearFlag_ERR]], [[LL_CRS_ClearFlag_ESYNC]], [[LL_CRS_ClearFlag_SYNCOK]], [[LL_CRS_ClearFlag_SYNCWARN]]

## Related
- [[STM32L412 CRS]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
