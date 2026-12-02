---
tags: [reference, register, stm32l412, exti]
status: stub
gen: f64b689a5c9c
---
# EXTI_IMR1

**Interrupt mask register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x000` |
| Address | EXTI: `0x40010400` |
| Reset value | `0xFF820000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->IMR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[EXTI_IMR1.MR31|MR31]] | read-write | Interrupt Mask on line 31 |
| [30] | [[EXTI_IMR1.MR30|MR30]] | read-write | Interrupt Mask on line 30 |
| [29] | [[EXTI_IMR1.MR29|MR29]] | read-write | Interrupt Mask on line 29 |
| [28] | [[EXTI_IMR1.MR28|MR28]] | read-write | Interrupt Mask on line 28 |
| [27] | [[EXTI_IMR1.MR27|MR27]] | read-write | Interrupt Mask on line 27 |
| [26] | [[EXTI_IMR1.MR26|MR26]] | read-write | Interrupt Mask on line 26 |
| [25] | [[EXTI_IMR1.MR25|MR25]] | read-write | Interrupt Mask on line 25 |
| [24] | [[EXTI_IMR1.MR24|MR24]] | read-write | Interrupt Mask on line 24 |
| [23] | [[EXTI_IMR1.MR23|MR23]] | read-write | Interrupt Mask on line 23 |
| [22] | [[EXTI_IMR1.MR22|MR22]] | read-write | Interrupt Mask on line 22 |
| [21] | [[EXTI_IMR1.MR21|MR21]] | read-write | Interrupt Mask on line 21 |
| [20] | [[EXTI_IMR1.MR20|MR20]] | read-write | Interrupt Mask on line 20 |
| [19] | [[EXTI_IMR1.MR19|MR19]] | read-write | Interrupt Mask on line 19 |
| [18] | [[EXTI_IMR1.MR18|MR18]] | read-write | Interrupt Mask on line 18 |
| [17] | [[EXTI_IMR1.MR17|MR17]] | read-write | Interrupt Mask on line 17 |
| [16] | [[EXTI_IMR1.MR16|MR16]] | read-write | Interrupt Mask on line 16 |
| [15] | [[EXTI_IMR1.MR15|MR15]] | read-write | Interrupt Mask on line 15 |
| [14] | [[EXTI_IMR1.MR14|MR14]] | read-write | Interrupt Mask on line 14 |
| [13] | [[EXTI_IMR1.MR13|MR13]] | read-write | Interrupt Mask on line 13 |
| [12] | [[EXTI_IMR1.MR12|MR12]] | read-write | Interrupt Mask on line 12 |
| [11] | [[EXTI_IMR1.MR11|MR11]] | read-write | Interrupt Mask on line 11 |
| [10] | [[EXTI_IMR1.MR10|MR10]] | read-write | Interrupt Mask on line 10 |
| [9] | [[EXTI_IMR1.MR9|MR9]] | read-write | Interrupt Mask on line 9 |
| [8] | [[EXTI_IMR1.MR8|MR8]] | read-write | Interrupt Mask on line 8 |
| [7] | [[EXTI_IMR1.MR7|MR7]] | read-write | Interrupt Mask on line 7 |
| [6] | [[EXTI_IMR1.MR6|MR6]] | read-write | Interrupt Mask on line 6 |
| [5] | [[EXTI_IMR1.MR5|MR5]] | read-write | Interrupt Mask on line 5 |
| [4] | [[EXTI_IMR1.MR4|MR4]] | read-write | Interrupt Mask on line 4 |
| [3] | [[EXTI_IMR1.MR3|MR3]] | read-write | Interrupt Mask on line 3 |
| [2] | [[EXTI_IMR1.MR2|MR2]] | read-write | Interrupt Mask on line 2 |
| [1] | [[EXTI_IMR1.MR1|MR1]] | read-write | Interrupt Mask on line 1 |
| [0] | [[EXTI_IMR1.MR0|MR0]] | read-write | Interrupt Mask on line 0 |

## Driver functions that use it
[[LL_EXTI_DisableIT_0_31]], [[LL_EXTI_EnableIT_0_31]], [[LL_EXTI_IsEnabledIT_0_31]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
