---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 852e37463d8d
---
# ADC1_ADC_JDR1

**ADC injected channel 1 data register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x080` |
| Address | ADC1: `0x50040080`, ADC2: `0x50040180` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[ADC1_ADC_JDR1.JDATA|JDATA]] | read-only | Injected data These bits are read-only. They contain the conversion result from injected channel y. The data are left -or right-aligned as described in Section 16.4.26: Data management. |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
