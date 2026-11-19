---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 1d0eb6580e07
---
# ADC1_ADC_JSQR

**ADC injected sequence register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x04C` |
| Address | ADC1: `0x5004004C`, ADC2: `0x5004014C` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [30:26] | [[ADC1_ADC_JSQR.JSQ4|JSQ4]] | read-write | 4th conversion in the injected sequence These bits are written by software with the channel number (0 to 18) assigned as the 4th in the injected conversion sequence. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |
| [24:20] | [[ADC1_ADC_JSQR.JSQ3|JSQ3]] | read-write | 3rd conversion in the injected sequence These bits are written by software with the channel number (0 to 18) assigned as the 3rd in the injected conversion sequence. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |
| [18:14] | [[ADC1_ADC_JSQR.JSQ2|JSQ2]] | read-write | 2nd conversion in the injected sequence These bits are written by software with the channel number (0 to 18) assigned as the 2nd in the injected conversion sequence. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |
| [12:8] | [[ADC1_ADC_JSQR.JSQ1|JSQ1]] | read-write | 1st conversion in the injected sequence These bits are written by software with the channel number (0 to 18) assigned as the 1st in the injected conversion sequence. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |
| [7:6] | [[ADC1_ADC_JSQR.JEXTEN|JEXTEN]] | read-write | External Trigger Enable and Polarity Selection for injected channels These bits are set and cleared by software to select the external trigger polarity and enable the trigger of an injected group. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing). Note: If JQM = 1 and if the Queue of Context becomes empty, the software and hardware triggers of the injected sequence are both internally disabled (refer to Section 16.4.21: Queue of context for injected conversions) |
| [5:2] | [[ADC1_ADC_JSQR.JEXTSEL|JEXTSEL]] | read-write | External Trigger Selection for injected group These bits select the external event used to trigger the start of conversion of an injected group: ... Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |
| [1:0] | [[ADC1_ADC_JSQR.JL|JL]] | read-write | Injected channel sequence length These bits are written by software to define the total number of conversions in the injected channel conversion sequence. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
