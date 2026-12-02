---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 6d14c457cd95
---
# PWR_SR1

**Power status register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x010` |
| Address | PWR: `0x40007010` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `PWR->SR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[PWR_SR1.WUFI|WUFI]] | read-only | Wakeup flag internal |
| [13] | [[PWR_SR1.EXT_SMPS_RDY|EXT_SMPS_RDY]] | read-only | External SMPS Ready |
| [8] | [[PWR_SR1.SBF|SBF]] | read-only | Standby flag |
| [4] | [[PWR_SR1.WUF5|WUF5]] | read-only | Wakeup flag 5 |
| [3] | [[PWR_SR1.WUF4|WUF4]] | read-only | Wakeup flag 4 |
| [2] | [[PWR_SR1.WUF3|WUF3]] | read-only | Wakeup flag 3 |
| [1] | [[PWR_SR1.WUF2|WUF2]] | read-only | Wakeup flag 2 |
| [0] | [[PWR_SR1.WUF1|WUF1]] | read-only | Wakeup flag 1 |

## Driver functions that use it
[[LL_PWR_IsActiveFlag_ExtSMPSReady]], [[LL_PWR_IsActiveFlag_InternWU]], [[LL_PWR_IsActiveFlag_SB]], [[LL_PWR_IsActiveFlag_WU1]], [[LL_PWR_IsActiveFlag_WU2]], [[LL_PWR_IsActiveFlag_WU3]], [[LL_PWR_IsActiveFlag_WU4]], [[LL_PWR_IsActiveFlag_WU5]]

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
