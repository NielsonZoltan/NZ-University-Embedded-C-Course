---
tags: [reference, register, stm32l412, exti]
status: stub
gen: dc85e7b8b7fb
---
# EXTI_SWIER1

**Software interrupt event register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x010` |
| Address | EXTI: `0x40010410` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->SWIER1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22] | [[EXTI_SWIER1.SWIER22|SWIER22]] | read-write | Software Interrupt on line 22 |
| [21] | [[EXTI_SWIER1.SWIER21|SWIER21]] | read-write | Software Interrupt on line 21 |
| [20] | [[EXTI_SWIER1.SWIER20|SWIER20]] | read-write | Software Interrupt on line 20 |
| [19] | [[EXTI_SWIER1.SWIER19|SWIER19]] | read-write | Software Interrupt on line 19 |
| [18] | [[EXTI_SWIER1.SWIER18|SWIER18]] | read-write | Software Interrupt on line 18 |
| [16] | [[EXTI_SWIER1.SWIER16|SWIER16]] | read-write | Software Interrupt on line 16 |
| [15] | [[EXTI_SWIER1.SWIER15|SWIER15]] | read-write | Software Interrupt on line 15 |
| [14] | [[EXTI_SWIER1.SWIER14|SWIER14]] | read-write | Software Interrupt on line 14 |
| [13] | [[EXTI_SWIER1.SWIER13|SWIER13]] | read-write | Software Interrupt on line 13 |
| [12] | [[EXTI_SWIER1.SWIER12|SWIER12]] | read-write | Software Interrupt on line 12 |
| [11] | [[EXTI_SWIER1.SWIER11|SWIER11]] | read-write | Software Interrupt on line 11 |
| [10] | [[EXTI_SWIER1.SWIER10|SWIER10]] | read-write | Software Interrupt on line 10 |
| [9] | [[EXTI_SWIER1.SWIER9|SWIER9]] | read-write | Software Interrupt on line 9 |
| [8] | [[EXTI_SWIER1.SWIER8|SWIER8]] | read-write | Software Interrupt on line 8 |
| [7] | [[EXTI_SWIER1.SWIER7|SWIER7]] | read-write | Software Interrupt on line 7 |
| [6] | [[EXTI_SWIER1.SWIER6|SWIER6]] | read-write | Software Interrupt on line 6 |
| [5] | [[EXTI_SWIER1.SWIER5|SWIER5]] | read-write | Software Interrupt on line 5 |
| [4] | [[EXTI_SWIER1.SWIER4|SWIER4]] | read-write | Software Interrupt on line 4 |
| [3] | [[EXTI_SWIER1.SWIER3|SWIER3]] | read-write | Software Interrupt on line 3 |
| [2] | [[EXTI_SWIER1.SWIER2|SWIER2]] | read-write | Software Interrupt on line 2 |
| [1] | [[EXTI_SWIER1.SWIER1|SWIER1]] | read-write | Software Interrupt on line 1 |
| [0] | [[EXTI_SWIER1.SWIER0|SWIER0]] | read-write | Software Interrupt on line 0 |

## Driver functions that use it
[[LL_EXTI_GenerateSWI_0_31]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
