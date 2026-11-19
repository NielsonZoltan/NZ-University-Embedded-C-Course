---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 2af11362361f
---
# LPTIM1_CNT

**Counter Register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x01C` |
| Address | LPTIM1: `0x40007C1C`, LPTIM2: `0x4000941C` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `LPTIM1->CNT` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[LPTIM1_CNT.CNT|CNT]] | read-only | Counter value |

## Driver functions that use it
[[LL_LPTIM_GetCounter]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
