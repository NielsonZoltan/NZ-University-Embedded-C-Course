---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 0db48d282eb1
---
# ADC1_ADC_ISR.JEOC

**Injected channel end of conversion flag This bit is set by hardware at the end of each injected conversion of a channel when a new data is available in the corresponding ADC_JDRy register. It is cleared by software writing 1 to it or by reading the corresponding ADC_JDRy register**

| | |
|---|---|
| Register | [[ADC1_ADC_ISR]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Injected channel conversion not complete (or the flag event was already acknowledged and cleared by software) |
| `0x1` | B_0x1 | Injected channel conversion complete |

## Related
- [[ADC1_ADC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
