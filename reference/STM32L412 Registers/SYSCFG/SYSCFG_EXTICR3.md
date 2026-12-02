---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: ccd07a28bc82
---
# SYSCFG_EXTICR3

**external interrupt configuration register 3**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x010` |
| Address | SYSCFG: `0x40010010` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14:12] | [[SYSCFG_EXTICR3.EXTI11|EXTI11]] | read-write | EXTI 11 configuration bits |
| [10:8] | [[SYSCFG_EXTICR3.EXTI10|EXTI10]] | read-write | EXTI 10 configuration bits |
| [6:4] | [[SYSCFG_EXTICR3.EXTI9|EXTI9]] | read-write | EXTI 9 configuration bits |
| [2:0] | [[SYSCFG_EXTICR3.EXTI8|EXTI8]] | read-write | EXTI 8 configuration bits |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
