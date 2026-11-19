---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: d5b28c1d26e5
---
# LPTIM1_OR

**option register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x020` |
| Address | LPTIM1: `0x40007C20`, LPTIM2: `0x40009420` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPTIM1->OR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [1] | [[LPTIM1_OR.OR_1|OR_1]] | read-write | Option register bit 1 |
| [0] | [[LPTIM1_OR.OR_0|OR_0]] | read-write | Option register bit 0 |

## Driver functions that use it
[[LL_LPTIM_SetInput1Src]], [[LL_LPTIM_SetInput2Src]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
