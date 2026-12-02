---
tags: [reference, register, stm32l412, adc]
status: stub
gen: a659e7b2108a
---
# ADC1_ADC_CALFACT

**ADC calibration factors**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x0B4` |
| Address | ADC1: `0x500400B4`, ADC2: `0x500401B4` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22:16] | [[ADC1_ADC_CALFACT.CALFACT_D|CALFACT_D]] | read-write | Calibration Factors in differential mode These bits are written by hardware or by software. Once a differential inputs calibration is complete, they are updated by hardware with the calibration factors. Software can write these bits with a new calibration factor. If the new calibration factor is different from the current one stored into the analog ADC, it is then applied once a new differential calibration is launched. Note: The software is allowed to write these bits only when ADEN = 1, ADSTART = 0 and JADSTART = 0 (ADC is enabled and no calibration is ongoing and no conversion is ongoing). |
| [6:0] | [[ADC1_ADC_CALFACT.CALFACT_S|CALFACT_S]] | read-write | Calibration Factors In single-ended mode These bits are written by hardware or by software. Once a single-ended inputs calibration is complete, they are updated by hardware with the calibration factors. Software can write these bits with a new calibration factor. If the new calibration factor is different from the current one stored into the analog ADC, it is then applied once a new single-ended calibration is launched. Note: The software is allowed to write these bits only when ADEN = 1, ADSTART = 0 and JADSTART = 0 (ADC is enabled and no calibration is ongoing and no conversion is ongoing). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
