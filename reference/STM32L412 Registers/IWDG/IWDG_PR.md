---
tags: [reference, register, stm32l412, iwdg]
status: stub
gen: 022b6c935eee
---
# IWDG_PR

**Prescaler register**

| | |
|---|---|
| Peripheral | [[STM32L412 IWDG|IWDG]] |
| Offset | `0x004` |
| Address | IWDG: `0x40003004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `IWDG->PR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [2:0] | [[IWDG_PR.PR|PR]] | read-write | Prescaler divider |

## Driver functions that use it
[[LL_IWDG_GetPrescaler]], [[LL_IWDG_SetPrescaler]]

## Related
- [[STM32L412 IWDG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
