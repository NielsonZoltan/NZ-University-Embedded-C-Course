---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: ea7512871266
---
# ADC1_ADC_JSQR.JEXTEN

**External Trigger Enable and Polarity Selection for injected channels These bits are set and cleared by software to select the external trigger polarity and enable the trigger of an injected group. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing). Note: If JQM = 1 and if the Queue of Context becomes empty, the software and hardware triggers of the injected sequence are both internally disabled (refer to Section 16.4.21: Queue of context for injected conversions)**

| | |
|---|---|
| Register | [[ADC1_ADC_JSQR]] |
| Bits | `[7:6]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | If JQDIS = 1 (queue disabled), Hardware trigger detection disabled (conversions can be launched by software) |
| `0x1` | B_0x1 | Hardware trigger detection on the rising edge |
| `0x2` | B_0x2 | Hardware trigger detection on the falling edge |
| `0x3` | B_0x3 | Hardware trigger detection on both the rising and falling edges |

## Related
- [[ADC1_ADC_JSQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
