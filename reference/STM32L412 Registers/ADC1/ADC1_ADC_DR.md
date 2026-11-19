---
tags: [reference, register, stm32l412, adc]
status: stub
gen: d732c1a1ee61
---
# ADC1_ADC_DR

**ADC regular data register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x040` |
| Address | ADC1: `0x50040040`, ADC2: `0x50040140` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[ADC1_ADC_DR.RDATA|RDATA]] | read-only | Regular data converted These bits are read-only. They contain the conversion result from the last converted regular channel. The data are left- or right-aligned as described in Section 16.4.26: Data management. |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
