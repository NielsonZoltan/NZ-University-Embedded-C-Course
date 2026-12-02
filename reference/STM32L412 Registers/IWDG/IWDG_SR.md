---
tags: [reference, register, stm32l412, iwdg]
status: stub
gen: 7dcf4347a3db
---
# IWDG_SR

**Status register**

| | |
|---|---|
| Peripheral | [[STM32L412 IWDG|IWDG]] |
| Offset | `0x00C` |
| Address | IWDG: `0x4000300C` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `IWDG->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [2] | [[IWDG_SR.WVU|WVU]] | read-only | Watchdog counter window value update |
| [1] | [[IWDG_SR.RVU|RVU]] | read-only | Watchdog counter reload value update |
| [0] | [[IWDG_SR.PVU|PVU]] | read-only | Watchdog prescaler value update |

## Driver functions that use it
[[LL_IWDG_IsActiveFlag_PVU]], [[LL_IWDG_IsActiveFlag_RVU]], [[LL_IWDG_IsActiveFlag_WVU]], [[LL_IWDG_IsReady]]

## Related
- [[STM32L412 IWDG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
