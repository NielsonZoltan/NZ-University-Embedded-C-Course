---
tags: [reference, register, stm32l412, adc]
status: stub
gen: b8bff81d2e0d
---
# ADC1_ADC_SQR2

**ADC regular sequence register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x034` |
| Address | ADC1: `0x50040034`, ADC2: `0x50040134` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [28:24] | [[ADC1_ADC_SQR2.SQ9|SQ9]] | read-write | 9th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 9th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [22:18] | [[ADC1_ADC_SQR2.SQ8|SQ8]] | read-write | 8th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 8th in the regular conversion sequence Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [16:12] | [[ADC1_ADC_SQR2.SQ7|SQ7]] | read-write | 7th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 7th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [10:6] | [[ADC1_ADC_SQR2.SQ6|SQ6]] | read-write | 6th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 6th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [4:0] | [[ADC1_ADC_SQR2.SQ5|SQ5]] | read-write | 5th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 5th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
