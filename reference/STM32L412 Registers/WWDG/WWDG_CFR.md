---
tags: [reference, register, stm32l412, wwdg]
status: stub
gen: cae138a71b97
---
# WWDG_CFR

**Configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 WWDG|WWDG]] |
| Offset | `0x004` |
| Address | WWDG: `0x40002C04` |
| Reset value | `0x0000007F` |
| Access | read-write |
| In C (CMSIS) | `WWDG->CFR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [9] | [[WWDG_CFR.EWI|EWI]] | read-write | Early wakeup interrupt |
| [8:7] | [[WWDG_CFR.WDGTB|WDGTB]] | read-write | Timer base |
| [6:0] | [[WWDG_CFR.W|W]] | read-write | 7-bit window value |

## Driver functions that use it
[[LL_WWDG_EnableIT_EWKUP]], [[LL_WWDG_GetPrescaler]], [[LL_WWDG_GetWindow]], [[LL_WWDG_IsEnabledIT_EWKUP]], [[LL_WWDG_SetPrescaler]], [[LL_WWDG_SetWindow]]

## Related
- [[STM32L412 WWDG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
