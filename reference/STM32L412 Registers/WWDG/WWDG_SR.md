---
tags: [reference, register, stm32l412, wwdg]
status: stub
gen: 7a401a7e8542
---
# WWDG_SR

**Status register**

| | |
|---|---|
| Peripheral | [[STM32L412 WWDG|WWDG]] |
| Offset | `0x008` |
| Address | WWDG: `0x40002C08` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `WWDG->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [0] | [[WWDG_SR.EWIF|EWIF]] | read-write | Early wakeup interrupt flag |

## Driver functions that use it
[[LL_WWDG_ClearFlag_EWKUP]], [[LL_WWDG_IsActiveFlag_EWKUP]]

## Related
- [[STM32L412 WWDG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
