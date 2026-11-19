---
tags: [reference, register, stm32l412, exti]
status: stub
gen: e43452caeaf5
---
# EXTI_SWIER2

**Software interrupt event register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x030` |
| Address | EXTI: `0x40010430` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->SWIER2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [6] | [[EXTI_SWIER2.SWI38|SWI38]] | read-write | Software interrupt on line 38 |
| [5] | [[EXTI_SWIER2.SWI37|SWI37]] | read-write | Software interrupt on line 37 |
| [4] | [[EXTI_SWIER2.SWI36|SWI36]] | read-write | Software interrupt on line 36 |
| [3] | [[EXTI_SWIER2.SWI35|SWI35]] | read-write | Software interrupt on line 35 |

## Driver functions that use it
[[LL_EXTI_GenerateSWI_32_63]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
