---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 38184b23a9e0
---
# ADC1_ADC_ISR.JQOVF

**Injected context queue overflow This bit is set by hardware when an Overflow of the Injected Queue of Context occurs. It is cleared by software writing 1 to it. Refer to Section 16.4.21: Queue of context for injected conversions for more information.**

| | |
|---|---|
| Register | [[ADC1_ADC_ISR]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | No injected context queue overflow occurred (or the flag event was already acknowledged and cleared by software) |
| `0x1` | B_0x1 | Injected context queue overflow has occurred |

## Related
- [[ADC1_ADC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
