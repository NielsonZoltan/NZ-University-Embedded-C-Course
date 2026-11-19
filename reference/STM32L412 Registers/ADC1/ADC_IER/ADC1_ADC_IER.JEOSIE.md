---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: d2dee8b06a2e
---
# ADC1_ADC_IER.JEOSIE

**End of injected sequence of conversions interrupt enable This bit is set and cleared by software to enable/disable the end of injected sequence of conversions interrupt. Note: The software is allowed to write this bit only when JADSTART = 0 (which ensures that no injected conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_IER]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | JEOS interrupt disabled |
| `0x1` | B_0x1 | JEOS interrupt enabled. An interrupt is generated when the JEOS bit is set. |

## Related
- [[ADC1_ADC_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
