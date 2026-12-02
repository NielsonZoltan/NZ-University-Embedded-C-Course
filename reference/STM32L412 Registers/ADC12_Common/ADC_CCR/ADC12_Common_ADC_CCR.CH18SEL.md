---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 24a5a2911084
---
# ADC12_Common_ADC_CCR.CH18SEL

**CH18 selection This bit is set and cleared by software to control channel 18.**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CCR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | V<sub>BAT</sub> channel disabled, dac_out2 selected. |
| `0x1` | B_0x1 | V<sub>BAT</sub> channel enabled |

## Related
- [[ADC12_Common_ADC_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
