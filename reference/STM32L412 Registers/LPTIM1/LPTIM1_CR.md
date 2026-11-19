---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 6402cb7986cd
---
# LPTIM1_CR

**Control Register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x010` |
| Address | LPTIM1: `0x40007C10`, LPTIM2: `0x40009410` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPTIM1->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [4] | [[LPTIM1_CR.RSTARE|RSTARE]] | read-write | RSTARE |
| [3] | [[LPTIM1_CR.COUNTRST|COUNTRST]] | read-write | COUNTRST |
| [2] | [[LPTIM1_CR.CNTSTRT|CNTSTRT]] | read-write | Timer start in continuous mode |
| [1] | [[LPTIM1_CR.SNGSTRT|SNGSTRT]] | read-write | LPTIM start in single mode |
| [0] | [[LPTIM1_CR.ENABLE|ENABLE]] | read-write | LPTIM Enable |

## Driver functions that use it
[[LL_LPTIM_Disable]], [[LL_LPTIM_DisableResetAfterRead]], [[LL_LPTIM_Enable]], [[LL_LPTIM_EnableResetAfterRead]], [[LL_LPTIM_IsEnabled]], [[LL_LPTIM_IsEnabledResetAfterRead]], [[LL_LPTIM_StartCounter]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
