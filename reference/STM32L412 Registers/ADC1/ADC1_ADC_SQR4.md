---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 0c76747b77c1
---
# ADC1_ADC_SQR4

**ADC regular sequence register 4**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x03C` |
| Address | ADC1: `0x5004003C`, ADC2: `0x5004013C` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10:6] | [[ADC1_ADC_SQR4.SQ16|SQ16]] | read-write | 16th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 16th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [4:0] | [[ADC1_ADC_SQR4.SQ15|SQ15]] | read-write | 15th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 15th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
