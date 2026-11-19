---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 985699f82eae
---
# ADC1_ADC_ISR.ADRDY

**ADC ready This bit is set by hardware after the ADC has been enabled (bit ADEN = 1) and when the ADC reaches a state where it is ready to accept conversion requests. It is cleared by software writing 1 to it.**

| | |
|---|---|
| Register | [[ADC1_ADC_ISR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | ADC not yet ready to start conversion (or the flag event was already acknowledged and cleared by software) |
| `0x1` | B_0x1 | ADC is ready to start conversion |

## Related
- [[ADC1_ADC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
