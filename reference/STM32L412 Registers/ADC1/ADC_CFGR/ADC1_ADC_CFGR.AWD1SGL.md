---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 90c4a50cf13d
---
# ADC1_ADC_CFGR.AWD1SGL

**Enable the watchdog 1 on a single channel or on all channels This bit is set and cleared by software to enable the analog watchdog on the channel identified by the AWD1CH[4:0] bits or on all the channels Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Analog watchdog 1 enabled on all channels |
| `0x1` | B_0x1 | Analog watchdog 1 enabled on a single channel |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
