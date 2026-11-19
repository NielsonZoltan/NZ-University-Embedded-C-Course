---
tags: [reference, register, stm32l412, adc]
status: stub
gen: bc714bdc5b95
---
# ADC1_ADC_SQR3

**ADC regular sequence register 3**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x038` |
| Address | ADC1: `0x50040038`, ADC2: `0x50040138` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [28:24] | [[ADC1_ADC_SQR3.SQ14|SQ14]] | read-write | 14th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 14th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [22:18] | [[ADC1_ADC_SQR3.SQ13|SQ13]] | read-write | 13th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 13th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [16:12] | [[ADC1_ADC_SQR3.SQ12|SQ12]] | read-write | 12th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 12th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [10:6] | [[ADC1_ADC_SQR3.SQ11|SQ11]] | read-write | 11th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 11th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [4:0] | [[ADC1_ADC_SQR3.SQ10|SQ10]] | read-write | 10th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 10th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
