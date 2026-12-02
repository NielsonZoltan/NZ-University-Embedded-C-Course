---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 1ae6e2a438ed
---
# ADC1_ADC_IER.AWD1IE

**Analog watchdog 1 interrupt enable This bit is set and cleared by software to enable/disable the analog watchdog 1 interrupt. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_IER]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Analog watchdog 1 interrupt disabled |
| `0x1` | B_0x1 | Analog watchdog 1 interrupt enabled |

## Related
- [[ADC1_ADC_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
