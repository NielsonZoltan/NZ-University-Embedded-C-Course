---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 124f7661019f
---
# LPTIM1_ICR

**Interrupt Clear Register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x004` |
| Address | LPTIM1: `0x40007C04`, LPTIM2: `0x40009404` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `LPTIM1->ICR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[LPTIM1_ICR.REPOKCF|REPOKCF]] | write-only | REPOKCF |
| [7] | [[LPTIM1_ICR.UECF|UECF]] | write-only | UECF |
| [6] | [[LPTIM1_ICR.DOWNCF|DOWNCF]] | write-only | Direction change to down Clear Flag |
| [5] | [[LPTIM1_ICR.UPCF|UPCF]] | write-only | Direction change to UP Clear Flag |
| [4] | [[LPTIM1_ICR.ARROKCF|ARROKCF]] | write-only | Autoreload register update OK Clear Flag |
| [3] | [[LPTIM1_ICR.CMPOKCF|CMPOKCF]] | write-only | Compare register update OK Clear Flag |
| [2] | [[LPTIM1_ICR.EXTTRIGCF|EXTTRIGCF]] | write-only | External trigger valid edge Clear Flag |
| [1] | [[LPTIM1_ICR.ARRMCF|ARRMCF]] | write-only | Autoreload match Clear Flag |
| [0] | [[LPTIM1_ICR.CMPMCF|CMPMCF]] | write-only | compare match Clear Flag |

## Driver functions that use it
[[LL_LPTIM_ClearFlag_ARRM]], [[LL_LPTIM_ClearFlag_ARROK]], [[LL_LPTIM_ClearFlag_CMPM]], [[LL_LPTIM_ClearFlag_CMPOK]], [[LL_LPTIM_ClearFlag_DOWN]], [[LL_LPTIM_ClearFlag_EXTTRIG]], [[LL_LPTIM_ClearFlag_REPOK]], [[LL_LPTIM_ClearFlag_UE]], [[LL_LPTIM_ClearFlag_UP]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
