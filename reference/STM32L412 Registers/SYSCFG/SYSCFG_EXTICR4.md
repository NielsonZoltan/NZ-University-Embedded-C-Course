---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: 384d57da16a1
---
# SYSCFG_EXTICR4

**external interrupt configuration register 4**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x014` |
| Address | SYSCFG: `0x40010014` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14:12] | [[SYSCFG_EXTICR4.EXTI15|EXTI15]] | read-write | EXTI15 configuration bits |
| [10:8] | [[SYSCFG_EXTICR4.EXTI14|EXTI14]] | read-write | EXTI14 configuration bits |
| [6:4] | [[SYSCFG_EXTICR4.EXTI13|EXTI13]] | read-write | EXTI13 configuration bits |
| [2:0] | [[SYSCFG_EXTICR4.EXTI12|EXTI12]] | read-write | EXTI12 configuration bits |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
