---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 98aec1a1253c
---
# ADC1_ADC_CR.DEEPPWD

**Deep-power-down enable This bit is set and cleared by software to put the ADC in Deep-power-down mode. Note: The software is allowed to write this bit only when the ADC is disabled (ADCAL = 0, JADSTART = 0, JADSTP = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0).**

| | |
|---|---|
| Register | [[ADC1_ADC_CR]] |
| Bits | `[29]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | ADC not in Deep-power down |
| `0x1` | B_0x1 | ADC in Deep-power-down (default reset state) |

## Related
- [[ADC1_ADC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
