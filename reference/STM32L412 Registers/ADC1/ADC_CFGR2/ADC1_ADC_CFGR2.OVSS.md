---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 8053959ede28
---
# ADC1_ADC_CFGR2.OVSS

**Oversampling shift This bitfield is set and cleared by software to define the right shifting applied to the raw oversampling result. Other codes reserved Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR2]] |
| Bits | `[8:5]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | No shift |
| `0x1` | B_0x1 | Shift 1-bit |
| `0x2` | B_0x2 | Shift 2-bits |
| `0x3` | B_0x3 | Shift 3-bits |
| `0x4` | B_0x4 | Shift 4-bits |
| `0x5` | B_0x5 | Shift 5-bits |
| `0x6` | B_0x6 | Shift 6-bits |
| `0x7` | B_0x7 | Shift 7-bits |
| `0x8` | B_0x8 | Shift 8-bits |

## Related
- [[ADC1_ADC_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
