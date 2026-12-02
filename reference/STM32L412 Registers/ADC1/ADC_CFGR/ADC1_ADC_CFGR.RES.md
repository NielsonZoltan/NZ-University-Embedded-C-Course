---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 8eadc4189480
---
# ADC1_ADC_CFGR.RES

**Data resolution These bits are written by software to select the resolution of the conversion. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[4:3]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | 12-bit |
| `0x1` | B_0x1 | 10-bit |
| `0x2` | B_0x2 | 8-bit |
| `0x3` | B_0x3 | 6-bit |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
