---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: e2f3bf3b87e1
---
# ADC1_ADC_SQR1.L

**Regular channel sequence length These bits are written by software to define the total number of conversions in the regular channel conversion sequence. ... Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_SQR1]] |
| Bits | `[3:0]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | 1 conversion |
| `0x1` | B_0x1 | 2 conversions |
| `0xF` | B_0xF | 16 conversions |

## Related
- [[ADC1_ADC_SQR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
