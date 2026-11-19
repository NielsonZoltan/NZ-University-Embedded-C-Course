---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 6262a6e1d3f1
---
# LPTIM1_CMP

**Compare Register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x014` |
| Address | LPTIM1: `0x40007C14`, LPTIM2: `0x40009414` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPTIM1->CMP` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[LPTIM1_CMP.CMP|CMP]] | read-write | Compare value |

## Driver functions that use it
[[LL_LPTIM_GetCompare]], [[LL_LPTIM_SetCompare]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
