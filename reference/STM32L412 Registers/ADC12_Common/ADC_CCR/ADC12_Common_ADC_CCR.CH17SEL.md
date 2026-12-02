---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 1c3c587649dc
---
# ADC12_Common_ADC_CCR.CH17SEL

**CH17 selection This bit is set and cleared by software to control channel 17.**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CCR]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Temperature sensor channel disabled, dac_out1 selected |
| `0x1` | B_0x1 | Temperature sensor channel enabled |

## Related
- [[ADC12_Common_ADC_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
