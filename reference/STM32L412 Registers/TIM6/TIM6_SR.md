---
tags: [reference, register, stm32l412, tim]
status: stub
gen: e60acf7e73ae
---
# TIM6_SR

**status register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM6|TIM6]] |
| Offset | `0x010` |
| Address | TIM6: `0x40001010` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM6->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [0] | [[TIM6_SR.UIF|UIF]] | read-write | Update interrupt flag |

## Related
- [[STM32L412 TIM6]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
