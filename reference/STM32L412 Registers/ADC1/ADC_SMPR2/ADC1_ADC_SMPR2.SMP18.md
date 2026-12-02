---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: dfab495f3deb
---
# ADC1_ADC_SMPR2.SMP18

**Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value.**

| | |
|---|---|
| Register | [[ADC1_ADC_SMPR2]] |
| Bits | `[26:24]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | 2.5 ADC clock cycles |
| `0x1` | B_0x1 | 6.5 ADC clock cycles |
| `0x2` | B_0x2 | 12.5 ADC clock cycles |
| `0x3` | B_0x3 | 24.5 ADC clock cycles |
| `0x4` | B_0x4 | 47.5 ADC clock cycles |
| `0x5` | B_0x5 | 92.5 ADC clock cycles |
| `0x6` | B_0x6 | 247.5 ADC clock cycles |
| `0x7` | B_0x7 | 640.5 ADC clock cycles |

## Related
- [[ADC1_ADC_SMPR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
