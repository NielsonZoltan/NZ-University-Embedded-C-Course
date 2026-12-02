---
tags: [reference, register, stm32l412, exti]
status: stub
gen: c3beb45ab82e
---
# EXTI_PR2

**Pending register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x034` |
| Address | EXTI: `0x40010434` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->PR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [6] | [[EXTI_PR2.PIF38|PIF38]] | read-write | Pending interrupt flag on line 38 |
| [5] | [[EXTI_PR2.PIF37|PIF37]] | read-write | Pending interrupt flag on line 37 |
| [4] | [[EXTI_PR2.PIF36|PIF36]] | read-write | Pending interrupt flag on line 36 |
| [3] | [[EXTI_PR2.PIF35|PIF35]] | read-write | Pending interrupt flag on line 35 |

## Driver functions that use it
[[LL_EXTI_ClearFlag_32_63]], [[LL_EXTI_IsActiveFlag_32_63]], [[LL_EXTI_ReadFlag_32_63]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
