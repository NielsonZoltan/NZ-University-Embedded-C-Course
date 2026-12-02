---
tags: [reference, register, stm32l412, wwdg]
status: stub
gen: 2c77e9abaaa8
---
# WWDG_CR

**Control register**

| | |
|---|---|
| Peripheral | [[STM32L412 WWDG|WWDG]] |
| Offset | `0x000` |
| Address | WWDG: `0x40002C00` |
| Reset value | `0x0000007F` |
| Access | read-write |
| In C (CMSIS) | `WWDG->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7] | [[WWDG_CR.WDGA|WDGA]] | read-write | Activation bit |
| [6:0] | [[WWDG_CR.T|T]] | read-write | 7-bit counter (MSB to LSB) |

## Driver functions that use it
[[LL_WWDG_Enable]], [[LL_WWDG_GetCounter]], [[LL_WWDG_IsEnabled]], [[LL_WWDG_SetCounter]]

## Related
- [[STM32L412 WWDG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
