---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 0250161acae5
---
# ADC1_ADC_ISR.EOS

**End of regular sequence flag This bit is set by hardware at the end of the conversions of a regular sequence of channels. It is cleared by software writing 1 to it.**

| | |
|---|---|
| Register | [[ADC1_ADC_ISR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Regular Conversions sequence not complete (or the flag event was already acknowledged and cleared by software) |
| `0x1` | B_0x1 | Regular Conversions sequence complete |

## Related
- [[ADC1_ADC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
