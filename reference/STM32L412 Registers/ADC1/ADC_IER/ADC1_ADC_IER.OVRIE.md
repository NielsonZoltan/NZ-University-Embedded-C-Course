---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: decc69902fba
---
# ADC1_ADC_IER.OVRIE

**Overrun interrupt enable This bit is set and cleared by software to enable/disable the Overrun interrupt of a regular conversion. Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no regular conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_IER]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Overrun interrupt disabled |
| `0x1` | B_0x1 | Overrun interrupt enabled. An interrupt is generated when the OVR bit is set. |

## Related
- [[ADC1_ADC_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
