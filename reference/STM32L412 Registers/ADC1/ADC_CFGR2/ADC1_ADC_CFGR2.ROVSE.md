---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 7073086aaa36
---
# ADC1_ADC_CFGR2.ROVSE

**Regular Oversampling Enable This bit is set and cleared by software to enable regular oversampling. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing)**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR2]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Regular Oversampling disabled |
| `0x1` | B_0x1 | Regular Oversampling enabled |

## Related
- [[ADC1_ADC_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
