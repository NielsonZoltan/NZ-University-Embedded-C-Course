---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 4ba0429c5bd7
---
# ADC1_ADC_CFGR.AWD1CH

**Analog watchdog 1 channel selection These bits are set and cleared by software. They select the input channel to be guarded by the analog watchdog. ..... others: reserved, must not be used Note: Some channels are not connected physically. Keep the corresponding AWD1CH[4:0] setting to the reset value. Note: The channel selected by AWD1CH must be also selected into the SQRi or JSQRi registers. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[30:26]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | ADC analog input channel 0 monitored by AWD1 (available on ADC1 only) |
| `0x1` | B_0x1 | ADC analog input channel 1 monitored by AWD1 |
| `0x12` | B_0x12 | ADC analog input channel 18 monitored by AWD1 |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
