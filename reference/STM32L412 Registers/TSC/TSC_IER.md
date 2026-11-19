---
tags: [reference, register, stm32l412, tsc]
status: stub
gen: 7ed1c8def608
---
# TSC_IER

**interrupt enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TSC|TSC]] |
| Offset | `0x004` |
| Address | TSC: `0x40024004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TSC->IER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [1] | [[TSC_IER.MCEIE|MCEIE]] | read-write | Max count error interrupt enable |
| [0] | [[TSC_IER.EOAIE|EOAIE]] | read-write | End of acquisition interrupt enable |

## Related
- [[STM32L412 TSC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
