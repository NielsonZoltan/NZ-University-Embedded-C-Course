---
tags: [reference, register, stm32l412, adc]
status: stub
gen: c3d5f38a55a6
---
# ADC1_ADC_SQR1

**ADC regular sequence register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x030` |
| Address | ADC1: `0x50040030`, ADC2: `0x50040130` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [28:24] | [[ADC1_ADC_SQR1.SQ4|SQ4]] | read-write | 4th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 4th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [22:18] | [[ADC1_ADC_SQR1.SQ3|SQ3]] | read-write | 3rd conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 3rd in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [16:12] | [[ADC1_ADC_SQR1.SQ2|SQ2]] | read-write | 2nd conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 2nd in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [10:6] | [[ADC1_ADC_SQR1.SQ1|SQ1]] | read-write | 1st conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 1st in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [3:0] | [[ADC1_ADC_SQR1.L|L]] | read-write | Regular channel sequence length These bits are written by software to define the total number of conversions in the regular channel conversion sequence. ... Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
