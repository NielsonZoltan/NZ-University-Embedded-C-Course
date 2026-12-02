---
tags: [reference, register, stm32l412, exti]
status: stub
gen: bd623e70341b
---
# EXTI_EMR2

**Event mask register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x024` |
| Address | EXTI: `0x40010424` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->EMR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7] | [[EXTI_EMR2.MR39|MR39]] | read-write | Event mask on external/internal line 39 |
| [6] | [[EXTI_EMR2.MR38|MR38]] | read-write | Event mask on external/internal line 38 |
| [5] | [[EXTI_EMR2.MR37|MR37]] | read-write | Event mask on external/internal line 37 |
| [4] | [[EXTI_EMR2.MR36|MR36]] | read-write | Event mask on external/internal line 36 |
| [3] | [[EXTI_EMR2.MR35|MR35]] | read-write | Event mask on external/internal line 35 |
| [2] | [[EXTI_EMR2.MR34|MR34]] | read-write | Event mask on external/internal line 34 |
| [1] | [[EXTI_EMR2.MR33|MR33]] | read-write | Event mask on external/internal line 33 |
| [0] | [[EXTI_EMR2.MR32|MR32]] | read-write | Event mask on external/internal line 32 |

## Driver functions that use it
[[LL_EXTI_DisableEvent_32_63]], [[LL_EXTI_EnableEvent_32_63]], [[LL_EXTI_IsEnabledEvent_32_63]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
