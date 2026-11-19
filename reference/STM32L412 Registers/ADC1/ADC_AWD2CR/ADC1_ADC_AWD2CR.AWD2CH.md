---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 2f1c93c7a93e
---
# ADC1_ADC_AWD2CR.AWD2CH

**Analog watchdog 2 channel selection These bits are set and cleared by software. They enable and select the input channels to be guarded by the analog watchdog 2. AWD2CH[i] = 0: ADC analog input channel i is not monitored by AWD2 AWD2CH[i] = 1: ADC analog input channel i is monitored by AWD2 When AWD2CH[18:0] = 000..0, the analog watchdog 2 is disabled Note: The channels selected by AWD2CH must be also selected into the SQRi or JSQRi registers. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically and must not be selected for the analog watchdog.**

| | |
|---|---|
| Register | [[ADC1_ADC_AWD2CR]] |
| Bits | `[18:0]` (19 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Related
- [[ADC1_ADC_AWD2CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
