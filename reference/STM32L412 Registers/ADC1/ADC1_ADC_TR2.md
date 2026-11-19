---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 274ccb971378
---
# ADC1_ADC_TR2

**ADC watchdog threshold register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x024` |
| Address | ADC1: `0x50040024`, ADC2: `0x50040124` |
| Reset value | `0x00FF0000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23:16] | [[ADC1_ADC_TR2.HT2|HT2]] | read-write | Analog watchdog 2 higher threshold These bits are written by software to define the higher threshold for the analog watchdog 2. Refer to Section 16.4.28: Analog window watchdog (AWD1EN, JAWD1EN, AWD1SGL, AWD1CH, AWD2CH, AWD3CH, AWD_HTx, AWD_LTx, AWDx) Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). |
| [7:0] | [[ADC1_ADC_TR2.LT2|LT2]] | read-write | Analog watchdog 2 lower threshold These bits are written by software to define the lower threshold for the analog watchdog 2. Refer to Section 16.4.28: Analog window watchdog (AWD1EN, JAWD1EN, AWD1SGL, AWD1CH, AWD2CH, AWD3CH, AWD_HTx, AWD_LTx, AWDx) Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
