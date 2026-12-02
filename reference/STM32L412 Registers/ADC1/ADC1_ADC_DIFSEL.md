---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 00328b9e1189
---
# ADC1_ADC_DIFSEL

**ADC differential mode selection register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x0B0` |
| Address | ADC1: `0x500400B0`, ADC2: `0x500401B0` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [18:0] | [[ADC1_ADC_DIFSEL.DIFSEL|DIFSEL]] | read-write | Differential mode for channels 18 to 0. These bits are set and cleared by software. They allow to select if a channel is configured as single-ended or differential mode. DIFSEL[i] = 0: ADC analog input channel is configured in single ended mode DIFSEL[i] = 1: ADC analog input channel i is configured in differential mode Note: The DIFSEL bits corresponding to channels that are either connected to a single-ended I/O port or to an internal channel must be kept their reset value (single-ended input mode). Note: The software is allowed to write these bits only when the ADC is disabled (ADCAL = 0, JADSTART = 0, JADSTP = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
