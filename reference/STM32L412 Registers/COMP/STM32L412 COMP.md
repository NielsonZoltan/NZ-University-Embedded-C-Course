---
tags: [reference, peripheral, stm32l412, comp]
status: stub
gen: 78bd0befdd19
---
# STM32L412 COMP

**Comparator** (COMP)

| | |
|---|---|
| Base address | `0x40010200` |
| Group | COMP |
| Interrupts | [[COMP_IRQn]] |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[COMP_COMP1_CSR|COMP1_CSR]] | Comparator 1 control and status register | `0x00000000` |
| `+0x004` | [[COMP_COMP2_CSR|COMP2_CSR]] | Comparator 2 control and status register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Analog Comparator]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
