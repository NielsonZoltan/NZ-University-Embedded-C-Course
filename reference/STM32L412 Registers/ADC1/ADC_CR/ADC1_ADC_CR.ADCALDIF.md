---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: c5e4676b8d12
---
# ADC1_ADC_CR.ADCALDIF

**Differential mode for calibration This bit is set and cleared by software to configure the single-ended or differential inputs mode for the calibration. Note: The software is allowed to write this bit only when the ADC is disabled and is not calibrating (ADCAL = 0, JADSTART = 0, JADSTP = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0).**

| | |
|---|---|
| Register | [[ADC1_ADC_CR]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Writing ADCAL launches a calibration in single-ended inputs mode. |
| `0x1` | B_0x1 | Writing ADCAL launches a calibration in differential inputs mode. |

## Related
- [[ADC1_ADC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
