---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 36c0f62b7ed5
---
# ADC12_Common_ADC_CCR.PRESC

**ADC prescaler These bits are set and cleared by software to select the frequency of the clock to the ADC. The clock is common for all the ADCs. other: reserved Note: The software is allowed to write these bits only when the ADC is disabled (ADCAL = 0, JADSTART = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0). The ADC prescaler value is applied only when CKMODE[1:0] = 00.**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CCR]] |
| Bits | `[21:18]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | input ADC clock not divided |
| `0x1` | B_0x1 | input ADC clock divided by 2 |
| `0x2` | B_0x2 | input ADC clock divided by 4 |
| `0x3` | B_0x3 | input ADC clock divided by 6 |
| `0x4` | B_0x4 | input ADC clock divided by 8 |
| `0x5` | B_0x5 | input ADC clock divided by 10 |
| `0x6` | B_0x6 | input ADC clock divided by 12 |
| `0x7` | B_0x7 | input ADC clock divided by 16 |
| `0x8` | B_0x8 | input ADC clock divided by 32 |
| `0x9` | B_0x9 | input ADC clock divided by 64 |
| `0xA` | B_0xA | input ADC clock divided by 128 |
| `0xB` | B_0xB | input ADC clock divided by 256 |

## Related
- [[ADC12_Common_ADC_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
