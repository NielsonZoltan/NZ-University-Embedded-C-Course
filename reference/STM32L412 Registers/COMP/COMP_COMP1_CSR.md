---
tags: [reference, register, stm32l412, comp]
status: stub
gen: 68f595f8f03e
---
# COMP_COMP1_CSR

**Comparator 1 control and status register**

| | |
|---|---|
| Peripheral | [[STM32L412 COMP|COMP]] |
| Offset | `0x000` |
| Address | COMP: `0x40010200` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[COMP_COMP1_CSR.COMP1_LOCK|COMP1_LOCK]] | write-only | COMP1_CSR register lock bit |
| [30] | [[COMP_COMP1_CSR.COMP1_VALUE|COMP1_VALUE]] | read-only | Comparator 1 output status bit |
| [23] | [[COMP_COMP1_CSR.COMP1_SCALEN|COMP1_SCALEN]] | read-write | Voltage scaler enable bit |
| [22] | [[COMP_COMP1_CSR.COMP1_BRGEN|COMP1_BRGEN]] | read-write | Scaler bridge enable |
| [20:18] | [[COMP_COMP1_CSR.COMP1_BLANKING|COMP1_BLANKING]] | read-write | Comparator 1 blanking source selection bits |
| [17:16] | [[COMP_COMP1_CSR.COMP1_HYST|COMP1_HYST]] | read-write | Comparator 1 hysteresis selection bits |
| [15] | [[COMP_COMP1_CSR.COMP1_POLARITY|COMP1_POLARITY]] | read-write | Comparator 1 polarity selection bit |
| [7] | [[COMP_COMP1_CSR.COMP1_INPSEL|COMP1_INPSEL]] | read-write | Comparator1 input plus selection bit |
| [6:4] | [[COMP_COMP1_CSR.COMP1_INMSEL|COMP1_INMSEL]] | read-write | Comparator 1 Input Minus connection configuration bit |
| [3:2] | [[COMP_COMP1_CSR.COMP1_PWRMODE|COMP1_PWRMODE]] | read-write | Power Mode of the comparator 1 |
| [0] | [[COMP_COMP1_CSR.COMP1_EN|COMP1_EN]] | read-write | Comparator 1 enable bit |

## Related
- [[STM32L412 COMP]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
