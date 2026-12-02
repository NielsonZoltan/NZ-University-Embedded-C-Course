---
tags: [reference, register, stm32l412, iwdg]
status: stub
gen: ebda8f9d81da
---
# IWDG_KR

**Key register**

| | |
|---|---|
| Peripheral | [[STM32L412 IWDG|IWDG]] |
| Offset | `0x000` |
| Address | IWDG: `0x40003000` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `IWDG->KR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[IWDG_KR.KEY|KEY]] | write-only | Key value (write only, read 0x0000) |

## Driver functions that use it
[[LL_IWDG_DisableWriteAccess]], [[LL_IWDG_Enable]], [[LL_IWDG_EnableWriteAccess]], [[LL_IWDG_ReloadCounter]]

## Related
- [[STM32L412 IWDG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
