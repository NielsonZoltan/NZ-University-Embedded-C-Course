---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: ecaf8a89fe6e
---
# ADC1_ADC_ISR.AWD2

**Analog watchdog 2 flag This bit is set by hardware when the converted voltage crosses the values programmed in the fields LT2[7:0] and HT2[7:0] of ADC_TR2 register. It is cleared by software writing 1 to it.**

| | |
|---|---|
| Register | [[ADC1_ADC_ISR]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | No analog watchdog 2 event occurred (or the flag event was already acknowledged and cleared by software) |
| `0x1` | B_0x1 | Analog watchdog 2 event occurred |

## Related
- [[ADC1_ADC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
