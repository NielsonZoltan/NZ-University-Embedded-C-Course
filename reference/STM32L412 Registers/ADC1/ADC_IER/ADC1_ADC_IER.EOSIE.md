---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 4d4f1b93033e
---
# ADC1_ADC_IER.EOSIE

**End of regular sequence of conversions interrupt enable This bit is set and cleared by software to enable/disable the end of regular sequence of conversions interrupt. Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no regular conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_IER]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | EOS interrupt disabled |
| `0x1` | B_0x1 | EOS interrupt enabled. An interrupt is generated when the EOS bit is set. |

## Related
- [[ADC1_ADC_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
