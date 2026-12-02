---
tags: [reference, register, stm32l412, rng]
status: stub
gen: 4d3d76e32f50
---
# RNG_SR

**status register**

| | |
|---|---|
| Peripheral | [[STM32L412 RNG|RNG]] |
| Offset | `0x004` |
| Address | RNG: `0x50060804` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `RNG->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [6] | [[RNG_SR.SEIS|SEIS]] | read-write | Seed error interrupt status |
| [5] | [[RNG_SR.CEIS|CEIS]] | read-write | Clock error interrupt status |
| [2] | [[RNG_SR.SECS|SECS]] | read-only | Seed error current status |
| [1] | [[RNG_SR.CECS|CECS]] | read-only | Clock error current status |
| [0] | [[RNG_SR.DRDY|DRDY]] | read-only | Data ready |

## Driver functions that use it
[[LL_RNG_ClearFlag_CEIS]], [[LL_RNG_ClearFlag_SEIS]], [[LL_RNG_IsActiveFlag_CECS]], [[LL_RNG_IsActiveFlag_CEIS]], [[LL_RNG_IsActiveFlag_DRDY]], [[LL_RNG_IsActiveFlag_SECS]], [[LL_RNG_IsActiveFlag_SEIS]]

## Related
- [[STM32L412 RNG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
