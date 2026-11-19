---
tags: [reference, register, stm32l412, iwdg]
status: stub
gen: 136aad24ae7f
---
# IWDG_RLR

**Reload register**

| | |
|---|---|
| Peripheral | [[STM32L412 IWDG|IWDG]] |
| Offset | `0x008` |
| Address | IWDG: `0x40003008` |
| Reset value | `0x00000FFF` |
| Access | read-write |
| In C (CMSIS) | `IWDG->RLR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [11:0] | [[IWDG_RLR.RL|RL]] | read-write | Watchdog counter reload value |

## Driver functions that use it
[[LL_IWDG_GetReloadCounter]], [[LL_IWDG_SetReloadCounter]]

## Related
- [[STM32L412 IWDG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
