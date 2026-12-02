---
tags: [reference, register, stm32l412, exti]
status: stub
gen: 11ab2a205e50
---
# EXTI_RTSR2

**Rising Trigger selection register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x028` |
| Address | EXTI: `0x40010428` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->RTSR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [6] | [[EXTI_RTSR2.RT38|RT38]] | read-write | Rising trigger event configuration bit of line 38 |
| [5] | [[EXTI_RTSR2.RT37|RT37]] | read-write | Rising trigger event configuration bit of line 37 |
| [4] | [[EXTI_RTSR2.RT36|RT36]] | read-write | Rising trigger event configuration bit of line 36 |
| [3] | [[EXTI_RTSR2.RT35|RT35]] | read-write | Rising trigger event configuration bit of line 35 |

## Driver functions that use it
[[LL_EXTI_DisableRisingTrig_32_63]], [[LL_EXTI_EnableRisingTrig_32_63]], [[LL_EXTI_IsEnabledRisingTrig_32_63]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
