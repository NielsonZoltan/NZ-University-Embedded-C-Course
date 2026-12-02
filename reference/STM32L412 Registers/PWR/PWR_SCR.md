---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 70041cc8fc77
---
# PWR_SCR

**Power status clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x018` |
| Address | PWR: `0x40007018` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `PWR->SCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[PWR_SCR.CSBF|CSBF]] | write-only | Clear standby flag |
| [4] | [[PWR_SCR.CWUF5|CWUF5]] | write-only | Clear wakeup flag 5 |
| [3] | [[PWR_SCR.CWUF4|CWUF4]] | write-only | Clear wakeup flag 4 |
| [2] | [[PWR_SCR.CWUF3|CWUF3]] | write-only | Clear wakeup flag 3 |
| [1] | [[PWR_SCR.CWUF2|CWUF2]] | write-only | Clear wakeup flag 2 |
| [0] | [[PWR_SCR.CWUF1|CWUF1]] | write-only | Clear wakeup flag 1 |

## Driver functions that use it
[[LL_PWR_ClearFlag_SB]], [[LL_PWR_ClearFlag_WU]], [[LL_PWR_ClearFlag_WU1]], [[LL_PWR_ClearFlag_WU2]], [[LL_PWR_ClearFlag_WU3]], [[LL_PWR_ClearFlag_WU4]], [[LL_PWR_ClearFlag_WU5]]

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
