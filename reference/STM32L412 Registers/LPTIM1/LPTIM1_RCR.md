---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 10537f7cbd36
---
# LPTIM1_RCR

**repetition register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x028` |
| Address | LPTIM1: `0x40007C28`, LPTIM2: `0x40009428` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPTIM1->RCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[LPTIM1_RCR.REP|REP]] | read-write | Repetition register value |

## Driver functions that use it
[[LL_LPTIM_GetRepetition]], [[LL_LPTIM_SetRepetition]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
