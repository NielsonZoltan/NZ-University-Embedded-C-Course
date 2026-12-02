---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: e259058e2298
---
# SYSCFG_EXTICR1

**external interrupt configuration register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x008` |
| Address | SYSCFG: `0x40010008` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14:12] | [[SYSCFG_EXTICR1.EXTI3|EXTI3]] | read-write | EXTI 3 configuration bits |
| [10:8] | [[SYSCFG_EXTICR1.EXTI2|EXTI2]] | read-write | EXTI 2 configuration bits |
| [6:4] | [[SYSCFG_EXTICR1.EXTI1|EXTI1]] | read-write | EXTI 1 configuration bits |
| [2:0] | [[SYSCFG_EXTICR1.EXTI0|EXTI0]] | read-write | EXTI 0 configuration bits |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
