---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 39e36cddabcd
---
# ADC12_Common_ADC_CCR.DUAL

**Dual ADC mode selection These bits are written by software to select the operating mode. All the ADCs independent: 00001 to 01001: Dual mode, master and slave ADCs working together All other combinations are reserved and must not be programmed Note: The software is allowed to write these bits only when the ADCs are disabled (ADCAL = 0, JADSTART = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0).**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CCR]] |
| Bits | `[4:0]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Independent mode |
| `0x1` | B_0x1 | Combined regular simultaneous + injected simultaneous mode |
| `0x2` | B_0x2 | Combined regular simultaneous + alternate trigger mode |
| `0x3` | B_0x3 | Combined Interleaved mode + injected simultaneous mode |
| `0x5` | B_0x5 | Injected simultaneous mode only |
| `0x6` | B_0x6 | Regular simultaneous mode only |
| `0x7` | B_0x7 | Interleaved mode only |
| `0x9` | B_0x9 | Alternate trigger mode only |

## Related
- [[ADC12_Common_ADC_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
