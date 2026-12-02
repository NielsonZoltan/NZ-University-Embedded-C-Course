---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 551e08eceeb6
---
# ADC1_ADC_JDR4

**ADC injected channel 4 data register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x08C` |
| Address | ADC1: `0x5004008C`, ADC2: `0x5004018C` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[ADC1_ADC_JDR4.JDATA|JDATA]] | read-only | Injected data These bits are read-only. They contain the conversion result from injected channel y. The data are left -or right-aligned as described in Section 16.4.26: Data management. |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
