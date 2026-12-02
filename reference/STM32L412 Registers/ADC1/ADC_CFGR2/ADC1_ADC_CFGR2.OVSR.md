---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 0e15ed367553
---
# ADC1_ADC_CFGR2.OVSR

**Oversampling ratio This bitfield is set and cleared by software to define the oversampling ratio. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR2]] |
| Bits | `[4:2]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | 2x |
| `0x1` | B_0x1 | 4x |
| `0x2` | B_0x2 | 8x |
| `0x3` | B_0x3 | 16x |
| `0x4` | B_0x4 | 32x |
| `0x5` | B_0x5 | 64x |
| `0x6` | B_0x6 | 128x |
| `0x7` | B_0x7 | 256x |

## Related
- [[ADC1_ADC_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
