---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 52d5216de371
---
# LPTIM1_IER

**Interrupt Enable Register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x008` |
| Address | LPTIM1: `0x40007C08`, LPTIM2: `0x40009408` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPTIM1->IER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[LPTIM1_IER.REPOKIE|REPOKIE]] | read-write | REPOKIE |
| [7] | [[LPTIM1_IER.UEIE|UEIE]] | read-write | UEIE |
| [6] | [[LPTIM1_IER.DOWNIE|DOWNIE]] | read-write | Direction change to down Interrupt Enable |
| [5] | [[LPTIM1_IER.UPIE|UPIE]] | read-write | Direction change to UP Interrupt Enable |
| [4] | [[LPTIM1_IER.ARROKIE|ARROKIE]] | read-write | Autoreload register update OK Interrupt Enable |
| [3] | [[LPTIM1_IER.CMPOKIE|CMPOKIE]] | read-write | Compare register update OK Interrupt Enable |
| [2] | [[LPTIM1_IER.EXTTRIGIE|EXTTRIGIE]] | read-write | External trigger valid edge Interrupt Enable |
| [1] | [[LPTIM1_IER.ARRMIE|ARRMIE]] | read-write | Autoreload match Interrupt Enable |
| [0] | [[LPTIM1_IER.CMPMIE|CMPMIE]] | read-write | Compare match Interrupt Enable |

## Driver functions that use it
[[LL_LPTIM_DisableIT_ARRM]], [[LL_LPTIM_DisableIT_ARROK]], [[LL_LPTIM_DisableIT_CMPM]], [[LL_LPTIM_DisableIT_CMPOK]], [[LL_LPTIM_DisableIT_DOWN]], [[LL_LPTIM_DisableIT_EXTTRIG]], [[LL_LPTIM_DisableIT_REPOK]], [[LL_LPTIM_DisableIT_UE]], [[LL_LPTIM_DisableIT_UP]], [[LL_LPTIM_EnableIT_ARRM]], [[LL_LPTIM_EnableIT_ARROK]], [[LL_LPTIM_EnableIT_CMPM]], [[LL_LPTIM_EnableIT_CMPOK]], [[LL_LPTIM_EnableIT_DOWN]], [[LL_LPTIM_EnableIT_EXTTRIG]], [[LL_LPTIM_EnableIT_REPOK]], [[LL_LPTIM_EnableIT_UE]], [[LL_LPTIM_EnableIT_UP]], [[LL_LPTIM_IsEnabledIT_ARRM]], [[LL_LPTIM_IsEnabledIT_ARROK]], [[LL_LPTIM_IsEnabledIT_CMPM]], [[LL_LPTIM_IsEnabledIT_CMPOK]], [[LL_LPTIM_IsEnabledIT_DOWN]], [[LL_LPTIM_IsEnabledIT_EXTTRIG]], [[LL_LPTIM_IsEnabledIT_REPOK]], [[LL_LPTIM_IsEnabledIT_UE]], [[LL_LPTIM_IsEnabledIT_UP]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
