---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 44ff0b2925a1
---
# ADC1_ADC_ISR.AWD3

**Analog watchdog 3 flag This bit is set by hardware when the converted voltage crosses the values programmed in the fields LT3[7:0] and HT3[7:0] of ADC_TR3 register. It is cleared by software writing 1 to it.**

| | |
|---|---|
| Register | [[ADC1_ADC_ISR]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | No analog watchdog 3 event occurred (or the flag event was already acknowledged and cleared by software) |
| `0x1` | B_0x1 | Analog watchdog 3 event occurred |

## Related
- [[ADC1_ADC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
