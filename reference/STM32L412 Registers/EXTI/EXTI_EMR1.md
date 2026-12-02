---
tags: [reference, register, stm32l412, exti]
status: stub
gen: 3d17a46a9a11
---
# EXTI_EMR1

**Event mask register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x004` |
| Address | EXTI: `0x40010404` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->EMR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[EXTI_EMR1.MR31|MR31]] | read-write | Event Mask on line 31 |
| [30] | [[EXTI_EMR1.MR30|MR30]] | read-write | Event Mask on line 30 |
| [29] | [[EXTI_EMR1.MR29|MR29]] | read-write | Event Mask on line 29 |
| [28] | [[EXTI_EMR1.MR28|MR28]] | read-write | Event Mask on line 28 |
| [27] | [[EXTI_EMR1.MR27|MR27]] | read-write | Event Mask on line 27 |
| [26] | [[EXTI_EMR1.MR26|MR26]] | read-write | Event Mask on line 26 |
| [25] | [[EXTI_EMR1.MR25|MR25]] | read-write | Event Mask on line 25 |
| [24] | [[EXTI_EMR1.MR24|MR24]] | read-write | Event Mask on line 24 |
| [23] | [[EXTI_EMR1.MR23|MR23]] | read-write | Event Mask on line 23 |
| [22] | [[EXTI_EMR1.MR22|MR22]] | read-write | Event Mask on line 22 |
| [21] | [[EXTI_EMR1.MR21|MR21]] | read-write | Event Mask on line 21 |
| [20] | [[EXTI_EMR1.MR20|MR20]] | read-write | Event Mask on line 20 |
| [19] | [[EXTI_EMR1.MR19|MR19]] | read-write | Event Mask on line 19 |
| [18] | [[EXTI_EMR1.MR18|MR18]] | read-write | Event Mask on line 18 |
| [17] | [[EXTI_EMR1.MR17|MR17]] | read-write | Event Mask on line 17 |
| [16] | [[EXTI_EMR1.MR16|MR16]] | read-write | Event Mask on line 16 |
| [15] | [[EXTI_EMR1.MR15|MR15]] | read-write | Event Mask on line 15 |
| [14] | [[EXTI_EMR1.MR14|MR14]] | read-write | Event Mask on line 14 |
| [13] | [[EXTI_EMR1.MR13|MR13]] | read-write | Event Mask on line 13 |
| [12] | [[EXTI_EMR1.MR12|MR12]] | read-write | Event Mask on line 12 |
| [11] | [[EXTI_EMR1.MR11|MR11]] | read-write | Event Mask on line 11 |
| [10] | [[EXTI_EMR1.MR10|MR10]] | read-write | Event Mask on line 10 |
| [9] | [[EXTI_EMR1.MR9|MR9]] | read-write | Event Mask on line 9 |
| [8] | [[EXTI_EMR1.MR8|MR8]] | read-write | Event Mask on line 8 |
| [7] | [[EXTI_EMR1.MR7|MR7]] | read-write | Event Mask on line 7 |
| [6] | [[EXTI_EMR1.MR6|MR6]] | read-write | Event Mask on line 6 |
| [5] | [[EXTI_EMR1.MR5|MR5]] | read-write | Event Mask on line 5 |
| [4] | [[EXTI_EMR1.MR4|MR4]] | read-write | Event Mask on line 4 |
| [3] | [[EXTI_EMR1.MR3|MR3]] | read-write | Event Mask on line 3 |
| [2] | [[EXTI_EMR1.MR2|MR2]] | read-write | Event Mask on line 2 |
| [1] | [[EXTI_EMR1.MR1|MR1]] | read-write | Event Mask on line 1 |
| [0] | [[EXTI_EMR1.MR0|MR0]] | read-write | Event Mask on line 0 |

## Driver functions that use it
[[LL_EXTI_DisableEvent_0_31]], [[LL_EXTI_EnableEvent_0_31]], [[LL_EXTI_IsEnabledEvent_0_31]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
