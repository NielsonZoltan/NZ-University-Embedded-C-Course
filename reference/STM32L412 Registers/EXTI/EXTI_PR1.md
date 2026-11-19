---
tags: [reference, register, stm32l412, exti]
status: stub
gen: da014eab21a8
---
# EXTI_PR1

**Pending register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x014` |
| Address | EXTI: `0x40010414` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->PR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22] | [[EXTI_PR1.PR22|PR22]] | read-write | Pending bit 22 |
| [21] | [[EXTI_PR1.PR21|PR21]] | read-write | Pending bit 21 |
| [20] | [[EXTI_PR1.PR20|PR20]] | read-write | Pending bit 20 |
| [19] | [[EXTI_PR1.PR19|PR19]] | read-write | Pending bit 19 |
| [18] | [[EXTI_PR1.PR18|PR18]] | read-write | Pending bit 18 |
| [16] | [[EXTI_PR1.PR16|PR16]] | read-write | Pending bit 16 |
| [15] | [[EXTI_PR1.PR15|PR15]] | read-write | Pending bit 15 |
| [14] | [[EXTI_PR1.PR14|PR14]] | read-write | Pending bit 14 |
| [13] | [[EXTI_PR1.PR13|PR13]] | read-write | Pending bit 13 |
| [12] | [[EXTI_PR1.PR12|PR12]] | read-write | Pending bit 12 |
| [11] | [[EXTI_PR1.PR11|PR11]] | read-write | Pending bit 11 |
| [10] | [[EXTI_PR1.PR10|PR10]] | read-write | Pending bit 10 |
| [9] | [[EXTI_PR1.PR9|PR9]] | read-write | Pending bit 9 |
| [8] | [[EXTI_PR1.PR8|PR8]] | read-write | Pending bit 8 |
| [7] | [[EXTI_PR1.PR7|PR7]] | read-write | Pending bit 7 |
| [6] | [[EXTI_PR1.PR6|PR6]] | read-write | Pending bit 6 |
| [5] | [[EXTI_PR1.PR5|PR5]] | read-write | Pending bit 5 |
| [4] | [[EXTI_PR1.PR4|PR4]] | read-write | Pending bit 4 |
| [3] | [[EXTI_PR1.PR3|PR3]] | read-write | Pending bit 3 |
| [2] | [[EXTI_PR1.PR2|PR2]] | read-write | Pending bit 2 |
| [1] | [[EXTI_PR1.PR1|PR1]] | read-write | Pending bit 1 |
| [0] | [[EXTI_PR1.PR0|PR0]] | read-write | Pending bit 0 |

## Driver functions that use it
[[LL_EXTI_ClearFlag_0_31]], [[LL_EXTI_IsActiveFlag_0_31]], [[LL_EXTI_ReadFlag_0_31]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
