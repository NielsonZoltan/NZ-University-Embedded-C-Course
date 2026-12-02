---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 062d1cf62718
---
# LPTIM1_ARR

**Autoreload Register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x018` |
| Address | LPTIM1: `0x40007C18`, LPTIM2: `0x40009418` |
| Reset value | `0x00000001` |
| Access | read-write |
| In C (CMSIS) | `LPTIM1->ARR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[LPTIM1_ARR.ARR|ARR]] | read-write | Auto reload value |

## Driver functions that use it
[[LL_LPTIM_GetAutoReload]], [[LL_LPTIM_SetAutoReload]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
