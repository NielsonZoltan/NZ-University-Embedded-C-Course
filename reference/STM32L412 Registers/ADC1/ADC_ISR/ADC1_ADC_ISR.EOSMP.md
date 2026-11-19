---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 568fdc6b4ddc
---
# ADC1_ADC_ISR.EOSMP

**End of sampling flag This bit is set by hardware during the conversion of any channel (only for regular channels), at the end of the sampling phase.**

| | |
|---|---|
| Register | [[ADC1_ADC_ISR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | not at the end of the sampling phase (or the flag event was already acknowledged and cleared by software) |
| `0x1` | B_0x1 | End of sampling phase reached |

## Related
- [[ADC1_ADC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
