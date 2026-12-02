---
tags: [reference, register, stm32l412, iwdg]
status: stub
gen: 9250f5f50407
---
# IWDG_WINR

**Window register**

| | |
|---|---|
| Peripheral | [[STM32L412 IWDG|IWDG]] |
| Offset | `0x010` |
| Address | IWDG: `0x40003010` |
| Reset value | `0x00000FFF` |
| Access | read-write |
| In C (CMSIS) | `IWDG->WINR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [11:0] | [[IWDG_WINR.WIN|WIN]] | read-write | Watchdog counter window value |

## Driver functions that use it
[[LL_IWDG_GetWindow]], [[LL_IWDG_SetWindow]]

## Related
- [[STM32L412 IWDG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
