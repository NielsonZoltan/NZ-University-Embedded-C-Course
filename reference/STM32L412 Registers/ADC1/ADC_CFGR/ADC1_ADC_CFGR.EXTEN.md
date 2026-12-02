---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 0806f9bd6f97
---
# ADC1_ADC_CFGR.EXTEN

**External trigger enable and polarity selection for regular channels These bits are set and cleared by software to select the external trigger polarity and enable the trigger of a regular group. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[11:10]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Hardware trigger detection disabled (conversions can be launched by software) |
| `0x1` | B_0x1 | Hardware trigger detection on the rising edge |
| `0x2` | B_0x2 | Hardware trigger detection on the falling edge |
| `0x3` | B_0x3 | Hardware trigger detection on both the rising and falling edges |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
