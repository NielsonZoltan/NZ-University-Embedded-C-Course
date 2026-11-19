---
tags: [reference, register, stm32l412, rng]
status: stub
gen: 06f4b0d94fa7
---
# RNG_DR

**data register**

| | |
|---|---|
| Peripheral | [[STM32L412 RNG|RNG]] |
| Offset | `0x008` |
| Address | RNG: `0x50060808` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `RNG->DR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[RNG_DR.RNDATA|RNDATA]] | read-only | Random data |

## Driver functions that use it
[[LL_RNG_ReadRandData32]]

## Related
- [[STM32L412 RNG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
