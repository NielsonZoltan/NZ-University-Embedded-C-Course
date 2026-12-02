---
tags: [reference, register, stm32l412, adc]
status: stub
gen: d9b2dd5ac1e0
---
# ADC1_ADC_ISR

**ADC interrupt and status register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x000` |
| Address | ADC1: `0x50040000`, ADC2: `0x50040100` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[ADC1_ADC_ISR.JQOVF|JQOVF]] | read-write | Injected context queue overflow This bit is set by hardware when an Overflow of the Injected Queue of Context occurs. It is cleared by software writing 1 to it. Refer to Section 16.4.21: Queue of context for injected conversions for more information. |
| [9] | [[ADC1_ADC_ISR.AWD3|AWD3]] | read-write | Analog watchdog 3 flag This bit is set by hardware when the converted voltage crosses the values programmed in the fields LT3[7:0] and HT3[7:0] of ADC_TR3 register. It is cleared by software writing 1 to it. |
| [8] | [[ADC1_ADC_ISR.AWD2|AWD2]] | read-write | Analog watchdog 2 flag This bit is set by hardware when the converted voltage crosses the values programmed in the fields LT2[7:0] and HT2[7:0] of ADC_TR2 register. It is cleared by software writing 1 to it. |
| [7] | [[ADC1_ADC_ISR.AWD1|AWD1]] | read-write | Analog watchdog 1 flag This bit is set by hardware when the converted voltage crosses the values programmed in the fields LT1[11:0] and HT1[11:0] of ADC_TR1 register. It is cleared by software. writing 1 to it. |
| [6] | [[ADC1_ADC_ISR.JEOS|JEOS]] | read-write | Injected channel end of sequence flag This bit is set by hardware at the end of the conversions of all injected channels in the group. It is cleared by software writing 1 to it. |
| [5] | [[ADC1_ADC_ISR.JEOC|JEOC]] | read-write | Injected channel end of conversion flag This bit is set by hardware at the end of each injected conversion of a channel when a new data is available in the corresponding ADC_JDRy register. It is cleared by software writing 1 to it or by reading the corresponding ADC_JDRy register |
| [4] | [[ADC1_ADC_ISR.OVR|OVR]] | read-write | ADC overrun This bit is set by hardware when an overrun occurs on a regular channel, meaning that a new conversion has completed while the EOC flag was already set. It is cleared by software writing 1 to it. |
| [3] | [[ADC1_ADC_ISR.EOS|EOS]] | read-write | End of regular sequence flag This bit is set by hardware at the end of the conversions of a regular sequence of channels. It is cleared by software writing 1 to it. |
| [2] | [[ADC1_ADC_ISR.EOC|EOC]] | read-write | End of conversion flag This bit is set by hardware at the end of each regular conversion of a channel when a new data is available in the ADC_DR register. It is cleared by software writing 1 to it or by reading the ADC_DR register |
| [1] | [[ADC1_ADC_ISR.EOSMP|EOSMP]] | read-write | End of sampling flag This bit is set by hardware during the conversion of any channel (only for regular channels), at the end of the sampling phase. |
| [0] | [[ADC1_ADC_ISR.ADRDY|ADRDY]] | read-write | ADC ready This bit is set by hardware after the ADC has been enabled (bit ADEN = 1) and when the ADC reaches a state where it is ready to accept conversion requests. It is cleared by software writing 1 to it. |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
