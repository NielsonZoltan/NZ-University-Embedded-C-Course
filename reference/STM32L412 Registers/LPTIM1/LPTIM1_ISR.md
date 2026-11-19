---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: bf9b1e11d6f0
---
# LPTIM1_ISR

**Interrupt and Status Register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x000` |
| Address | LPTIM1: `0x40007C00`, LPTIM2: `0x40009400` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `LPTIM1->ISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[LPTIM1_ISR.REPOK|REPOK]] | read-only | REPOK |
| [7] | [[LPTIM1_ISR.UE|UE]] | read-only | UE |
| [6] | [[LPTIM1_ISR.DOWN|DOWN]] | read-only | Counter direction change up to down |
| [5] | [[LPTIM1_ISR.UP|UP]] | read-only | Counter direction change down to up |
| [4] | [[LPTIM1_ISR.ARROK|ARROK]] | read-only | Autoreload register update OK |
| [3] | [[LPTIM1_ISR.CMPOK|CMPOK]] | read-only | Compare register update OK |
| [2] | [[LPTIM1_ISR.EXTTRIG|EXTTRIG]] | read-only | External trigger edge event |
| [1] | [[LPTIM1_ISR.ARRM|ARRM]] | read-only | Autoreload match |
| [0] | [[LPTIM1_ISR.CMPM|CMPM]] | read-only | Compare match |

## Driver functions that use it
[[LL_LPTIM_IsActiveFlag_ARRM]], [[LL_LPTIM_IsActiveFlag_ARROK]], [[LL_LPTIM_IsActiveFlag_CMPM]], [[LL_LPTIM_IsActiveFlag_CMPOK]], [[LL_LPTIM_IsActiveFlag_DOWN]], [[LL_LPTIM_IsActiveFlag_EXTTRIG]], [[LL_LPTIM_IsActiveFlag_REPOK]], [[LL_LPTIM_IsActiveFlag_UE]], [[LL_LPTIM_IsActiveFlag_UP]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
