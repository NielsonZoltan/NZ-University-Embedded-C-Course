---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 6538506cf215
---
# ADC1_ADC_JSQR.JL

**Injected channel sequence length These bits are written by software to define the total number of conversions in the injected channel conversion sequence. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_JSQR]] |
| Bits | `[1:0]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | 1 conversion |
| `0x1` | B_0x1 | 2 conversions |
| `0x2` | B_0x2 | 3 conversions |
| `0x3` | B_0x3 | 4 conversions |

## Related
- [[ADC1_ADC_JSQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
