---
tags: [reference, register, stm32l412, tsc]
status: stub
gen: e86fd8793ec5
---
# TSC_ICR

**interrupt clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 TSC|TSC]] |
| Offset | `0x008` |
| Address | TSC: `0x40024008` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TSC->ICR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [1] | [[TSC_ICR.MCEIC|MCEIC]] | read-write | Max count error interrupt clear |
| [0] | [[TSC_ICR.EOAIC|EOAIC]] | read-write | End of acquisition interrupt clear |

## Related
- [[STM32L412 TSC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
