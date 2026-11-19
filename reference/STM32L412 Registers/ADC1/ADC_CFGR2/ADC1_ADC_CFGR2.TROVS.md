---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 5cc5f781bab9
---
# ADC1_ADC_CFGR2.TROVS

**Triggered Regular Oversampling This bit is set and cleared by software to enable triggered oversampling Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR2]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | All oversampled conversions for a channel are done consecutively following a trigger |
| `0x1` | B_0x1 | Each oversampled conversion for a channel needs a new trigger |

## Related
- [[ADC1_ADC_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
