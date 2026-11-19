---
tags: [reference, register, stm32l412, exti]
status: stub
gen: c3df3505bb6a
---
# EXTI_FTSR2

**Falling Trigger selection register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x02C` |
| Address | EXTI: `0x4001042C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->FTSR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [6] | [[EXTI_FTSR2.FT38|FT38]] | read-write | Falling trigger event configuration bit of line 38 |
| [5] | [[EXTI_FTSR2.FT37|FT37]] | read-write | Falling trigger event configuration bit of line 37 |
| [4] | [[EXTI_FTSR2.FT36|FT36]] | read-write | Falling trigger event configuration bit of line 36 |
| [3] | [[EXTI_FTSR2.FT35|FT35]] | read-write | Falling trigger event configuration bit of line 35 |

## Driver functions that use it
[[LL_EXTI_DisableFallingTrig_32_63]], [[LL_EXTI_EnableFallingTrig_32_63]], [[LL_EXTI_IsEnabledFallingTrig_32_63]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
