---
tags: [reference, peripheral, stm32l412, adc]
status: stub
gen: 0239b64b439a
---
# STM32L412 ADC12_Common

**Analog-to-Digital Converter** (ADC12_Common)

| | |
|---|---|
| Base address | `0x50040300` |
| Group | ADC |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[ADC12_Common_ADC_CSR|ADC_CSR]] | ADC common status register | `0x00000000` |
| `+0x008` | [[ADC12_Common_ADC_CCR|ADC_CCR]] | ADC common control register | `0x00000000` |
| `+0x00C` | [[ADC12_Common_ADC_CDR|ADC_CDR]] | ADC common regular data register for dual mode | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[ADC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
