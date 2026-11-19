---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 8cded89b6de2
---
# ADC12_Common_ADC_CCR.DELAY

**Delay between 2 sampling phases These bits are set and cleared by software. These bits are used in dual interleaved modes. Refer to Table 112 for the value of ADC resolution versus DELAY bits values. Note: The software is allowed to write these bits only when the ADCs are disabled (ADCAL = 0, JADSTART = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0).**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CCR]] |
| Bits | `[11:8]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Related
- [[ADC12_Common_ADC_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
