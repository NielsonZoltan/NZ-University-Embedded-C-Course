---
tags: [reference, register, stm32l412, comp]
status: stub
gen: 738adea62548
---
# COMP_COMP2_CSR

**Comparator 2 control and status register**

| | |
|---|---|
| Peripheral | [[STM32L412 COMP|COMP]] |
| Offset | `0x004` |
| Address | COMP: `0x40010204` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[COMP_COMP2_CSR.COMP2_LOCK|COMP2_LOCK]] | write-only | COMP2_CSR register lock bit |
| [30] | [[COMP_COMP2_CSR.COMP2_VALUE|COMP2_VALUE]] | read-only | Comparator 2 output status bit |
| [23] | [[COMP_COMP2_CSR.COMP2_SCALEN|COMP2_SCALEN]] | read-write | Voltage scaler enable bit |
| [22] | [[COMP_COMP2_CSR.COMP2_BRGEN|COMP2_BRGEN]] | read-write | Scaler bridge enable |
| [20:18] | [[COMP_COMP2_CSR.COMP2_BLANKING|COMP2_BLANKING]] | read-write | Comparator 2 blanking source selection bits |
| [17:16] | [[COMP_COMP2_CSR.COMP2_HYST|COMP2_HYST]] | read-write | Comparator 2 hysteresis selection bits |
| [15] | [[COMP_COMP2_CSR.COMP2_POLARITY|COMP2_POLARITY]] | read-write | Comparator 2 polarity selection bit |
| [9] | [[COMP_COMP2_CSR.COMP2_WINMODE|COMP2_WINMODE]] | read-write | Windows mode selection bit |
| [7] | [[COMP_COMP2_CSR.COMP2_INPSEL|COMP2_INPSEL]] | read-write | Comparator 2 Input Plus connection configuration bit |
| [6:4] | [[COMP_COMP2_CSR.COMP2_INMSEL|COMP2_INMSEL]] | read-write | Comparator 2 Input Minus connection configuration bit |
| [3:2] | [[COMP_COMP2_CSR.COMP2_PWRMODE|COMP2_PWRMODE]] | read-write | Power Mode of the comparator 2 |
| [0] | [[COMP_COMP2_CSR.COMP2_EN|COMP2_EN]] | read-write | Comparator 2 enable bit |

## Related
- [[STM32L412 COMP]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
