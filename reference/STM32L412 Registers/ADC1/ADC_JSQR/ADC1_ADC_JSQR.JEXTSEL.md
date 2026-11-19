---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: b0453d2cf605
---
# ADC1_ADC_JSQR.JEXTSEL

**External Trigger Selection for injected group These bits select the external event used to trigger the start of conversion of an injected group: ... Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_JSQR]] |
| Bits | `[5:2]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Event 0 |
| `0x1` | B_0x1 | Event 1 |
| `0x2` | B_0x2 | Event 2 |
| `0x3` | B_0x3 | Event 3 |
| `0x4` | B_0x4 | Event 4 |
| `0x5` | B_0x5 | Event 5 |
| `0x6` | B_0x6 | Event 6 |
| `0x7` | B_0x7 | Event 7 |
| `0xF` | B_0xF | Event 15 |

## Related
- [[ADC1_ADC_JSQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
