---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: fb18904006e7
---
# SYSCFG_EXTICR2

**external interrupt configuration register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x00C` |
| Address | SYSCFG: `0x4001000C` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14:12] | [[SYSCFG_EXTICR2.EXTI7|EXTI7]] | read-write | EXTI 7 configuration bits |
| [10:8] | [[SYSCFG_EXTICR2.EXTI6|EXTI6]] | read-write | EXTI 6 configuration bits |
| [6:4] | [[SYSCFG_EXTICR2.EXTI5|EXTI5]] | read-write | EXTI 5 configuration bits |
| [2:0] | [[SYSCFG_EXTICR2.EXTI4|EXTI4]] | read-write | EXTI 4 configuration bits |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
