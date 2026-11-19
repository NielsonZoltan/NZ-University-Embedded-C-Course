---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 1191e3f15f05
---
# ADC1_ADC_CR.ADDIS

**ADC disable command This bit is set by software to disable the ADC (ADDIS command) and put it into power-down state (OFF state). It is cleared by hardware once the ADC is effectively disabled (ADEN is also cleared by hardware at this time). Note: The software is allowed to set ADDIS only when ADEN = 1 and both ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing)**

| | |
|---|---|
| Register | [[ADC1_ADC_CR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | no ADDIS command ongoing |
| `0x1` | B_0x1 | Write 1 to disable the ADC. Read 1 means that an ADDIS command is in progress. |

## Related
- [[ADC1_ADC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
