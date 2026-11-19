---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: dd438fbd51d4
---
# ADC1_ADC_SMPR1.SMPPLUS

**Addition of one clock cycle to the sampling time To make sure no conversion is ongoing, the software is allowed to write this bit only when ADSTART= 0 and JADSTART= 0.**

| | |
|---|---|
| Register | [[ADC1_ADC_SMPR1]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x1` | B_0x1 | 2.5 ADC clock cycle sampling time becomes 3.5 ADC clock cycles for the ADC_SMPR1 and ADC_SMPR2 registers. |
| `0x0` | B_0x0 | The sampling time remains set to 2.5 ADC clock cycles remains |

## Related
- [[ADC1_ADC_SMPR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
