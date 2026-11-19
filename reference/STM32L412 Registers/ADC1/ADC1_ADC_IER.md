---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 021f17cb850b
---
# ADC1_ADC_IER

**ADC interrupt enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x004` |
| Address | ADC1: `0x50040004`, ADC2: `0x50040104` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[ADC1_ADC_IER.JQOVFIE|JQOVFIE]] | read-write | Injected context queue overflow interrupt enable This bit is set and cleared by software to enable/disable the Injected Context Queue Overflow interrupt. Note: The software is allowed to write this bit only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |
| [9] | [[ADC1_ADC_IER.AWD3IE|AWD3IE]] | read-write | Analog watchdog 3 interrupt enable This bit is set and cleared by software to enable/disable the analog watchdog 2 interrupt. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). |
| [8] | [[ADC1_ADC_IER.AWD2IE|AWD2IE]] | read-write | Analog watchdog 2 interrupt enable This bit is set and cleared by software to enable/disable the analog watchdog 2 interrupt. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). |
| [7] | [[ADC1_ADC_IER.AWD1IE|AWD1IE]] | read-write | Analog watchdog 1 interrupt enable This bit is set and cleared by software to enable/disable the analog watchdog 1 interrupt. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). |
| [6] | [[ADC1_ADC_IER.JEOSIE|JEOSIE]] | read-write | End of injected sequence of conversions interrupt enable This bit is set and cleared by software to enable/disable the end of injected sequence of conversions interrupt. Note: The software is allowed to write this bit only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |
| [5] | [[ADC1_ADC_IER.JEOCIE|JEOCIE]] | read-write | End of injected conversion interrupt enable This bit is set and cleared by software to enable/disable the end of an injected conversion interrupt. Note: The software is allowed to write this bit only when JADSTART = 0 (which ensures that no injected conversion is ongoing). |
| [4] | [[ADC1_ADC_IER.OVRIE|OVRIE]] | read-write | Overrun interrupt enable This bit is set and cleared by software to enable/disable the Overrun interrupt of a regular conversion. Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [3] | [[ADC1_ADC_IER.EOSIE|EOSIE]] | read-write | End of regular sequence of conversions interrupt enable This bit is set and cleared by software to enable/disable the end of regular sequence of conversions interrupt. Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [2] | [[ADC1_ADC_IER.EOCIE|EOCIE]] | read-write | End of regular conversion interrupt enable This bit is set and cleared by software to enable/disable the end of a regular conversion interrupt. Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [1] | [[ADC1_ADC_IER.EOSMPIE|EOSMPIE]] | read-write | End of sampling flag interrupt enable for regular conversions This bit is set and cleared by software to enable/disable the end of the sampling phase interrupt for regular conversions. Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [0] | [[ADC1_ADC_IER.ADRDYIE|ADRDYIE]] | read-write | ADC ready interrupt enable This bit is set and cleared by software to enable/disable the ADC Ready interrupt. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
