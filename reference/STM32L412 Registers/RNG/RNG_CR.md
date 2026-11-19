---
tags: [reference, register, stm32l412, rng]
status: stub
gen: b918b47bd623
---
# RNG_CR

**control register**

| | |
|---|---|
| Peripheral | [[STM32L412 RNG|RNG]] |
| Offset | `0x000` |
| Address | RNG: `0x50060800` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RNG->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [3] | [[RNG_CR.IE|IE]] | read-write | Interrupt enable |
| [2] | [[RNG_CR.RNGEN|RNGEN]] | read-write | Random number generator enable |

## Driver functions that use it
[[LL_RNG_ConfigLock]], [[LL_RNG_Disable]], [[LL_RNG_DisableClkErrorDetect]], [[LL_RNG_DisableCondReset]], [[LL_RNG_DisableIT]], [[LL_RNG_DisableNistCompliance]], [[LL_RNG_Enable]], [[LL_RNG_EnableClkErrorDetect]], [[LL_RNG_EnableCondReset]], [[LL_RNG_EnableIT]], [[LL_RNG_EnableNistCompliance]], [[LL_RNG_GetClockDivider]], [[LL_RNG_GetConfig1]], [[LL_RNG_GetConfig2]], [[LL_RNG_GetConfig3]], [[LL_RNG_IsConfigLocked]], [[LL_RNG_IsEnabled]], [[LL_RNG_IsEnabledClkErrorDetect]], [[LL_RNG_IsEnabledCondReset]], [[LL_RNG_IsEnabledIT]], [[LL_RNG_IsEnabledNistCompliance]], [[LL_RNG_SetClockDivider]], [[LL_RNG_SetConfig1]], [[LL_RNG_SetConfig2]], [[LL_RNG_SetConfig3]]

## Related
- [[STM32L412 RNG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
