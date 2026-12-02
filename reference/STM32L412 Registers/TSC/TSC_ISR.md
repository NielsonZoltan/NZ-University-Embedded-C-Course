---
tags: [reference, register, stm32l412, tsc]
status: stub
gen: cd423ae57d08
---
# TSC_ISR

**interrupt status register**

| | |
|---|---|
| Peripheral | [[STM32L412 TSC|TSC]] |
| Offset | `0x00C` |
| Address | TSC: `0x4002400C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TSC->ISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [1] | [[TSC_ISR.MCEF|MCEF]] | read-write | Max count error flag |
| [0] | [[TSC_ISR.EOAF|EOAF]] | read-write | End of acquisition flag |

## Related
- [[STM32L412 TSC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
