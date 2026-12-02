---
tags: [reference, register, stm32l412, adc]
status: stub
gen: ed64d67d945f
---
# ADC12_Common_ADC_CSR

**ADC common status register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC12_Common|ADC12_Common]] |
| Offset | `0x000` |
| Address | ADC12_Common: `0x50040300` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [26] | [[ADC12_Common_ADC_CSR.JQOVF_SLV|JQOVF_SLV]] | read-only | Injected Context Queue Overflow flag of the slave ADC This bit is a copy of the JQOVF bit in the corresponding ADC_ISR register. |
| [25] | [[ADC12_Common_ADC_CSR.AWD3_SLV|AWD3_SLV]] | read-only | Analog watchdog 3 flag of the slave ADC This bit is a copy of the AWD3 bit in the corresponding ADC_ISR register. |
| [24] | [[ADC12_Common_ADC_CSR.AWD2_SLV|AWD2_SLV]] | read-only | Analog watchdog 2 flag of the slave ADC This bit is a copy of the AWD2 bit in the corresponding ADC_ISR register. |
| [23] | [[ADC12_Common_ADC_CSR.AWD1_SLV|AWD1_SLV]] | read-only | Analog watchdog 1 flag of the slave ADC This bit is a copy of the AWD1 bit in the corresponding ADC_ISR register. |
| [22] | [[ADC12_Common_ADC_CSR.JEOS_SLV|JEOS_SLV]] | read-only | End of injected sequence flag of the slave ADC This bit is a copy of the JEOS bit in the corresponding ADC_ISR register. |
| [21] | [[ADC12_Common_ADC_CSR.JEOC_SLV|JEOC_SLV]] | read-only | End of injected conversion flag of the slave ADC This bit is a copy of the JEOC bit in the corresponding ADC_ISR register. |
| [20] | [[ADC12_Common_ADC_CSR.OVR_SLV|OVR_SLV]] | read-only | Overrun flag of the slave ADC This bit is a copy of the OVR bit in the corresponding ADC_ISR register. |
| [19] | [[ADC12_Common_ADC_CSR.EOS_SLV|EOS_SLV]] | read-only | End of regular sequence flag of the slave ADC. This bit is a copy of the EOS bit in the corresponding ADC_ISR register. |
| [18] | [[ADC12_Common_ADC_CSR.EOC_SLV|EOC_SLV]] | read-only | End of regular conversion of the slave ADC This bit is a copy of the EOC bit in the corresponding ADC_ISR register. |
| [17] | [[ADC12_Common_ADC_CSR.EOSMP_SLV|EOSMP_SLV]] | read-only | End of Sampling phase flag of the slave ADC This bit is a copy of the EOSMP2 bit in the corresponding ADC_ISR register. |
| [16] | [[ADC12_Common_ADC_CSR.ADRDY_SLV|ADRDY_SLV]] | read-only | Slave ADC ready This bit is a copy of the ADRDY bit in the corresponding ADC_ISR register. |
| [10] | [[ADC12_Common_ADC_CSR.JQOVF_MST|JQOVF_MST]] | read-only | Injected Context Queue Overflow flag of the master ADC This bit is a copy of the JQOVF bit in the corresponding ADC_ISR register. |
| [9] | [[ADC12_Common_ADC_CSR.AWD3_MST|AWD3_MST]] | read-only | Analog watchdog 3 flag of the master ADC This bit is a copy of the AWD3 bit in the corresponding ADC_ISR register. |
| [8] | [[ADC12_Common_ADC_CSR.AWD2_MST|AWD2_MST]] | read-only | Analog watchdog 2 flag of the master ADC This bit is a copy of the AWD2 bit in the corresponding ADC_ISR register. |
| [7] | [[ADC12_Common_ADC_CSR.AWD1_MST|AWD1_MST]] | read-only | Analog watchdog 1 flag of the master ADC This bit is a copy of the AWD1 bit in the corresponding ADC_ISR register. |
| [6] | [[ADC12_Common_ADC_CSR.JEOS_MST|JEOS_MST]] | read-only | End of injected sequence flag of the master ADC This bit is a copy of the JEOS bit in the corresponding ADC_ISR register. |
| [5] | [[ADC12_Common_ADC_CSR.JEOC_MST|JEOC_MST]] | read-only | End of injected conversion flag of the master ADC This bit is a copy of the JEOC bit in the corresponding ADC_ISR register. |
| [4] | [[ADC12_Common_ADC_CSR.OVR_MST|OVR_MST]] | read-only | Overrun flag of the master ADC This bit is a copy of the OVR bit in the corresponding ADC_ISR register. |
| [3] | [[ADC12_Common_ADC_CSR.EOS_MST|EOS_MST]] | read-only | End of regular sequence flag of the master ADC This bit is a copy of the EOS bit in the corresponding ADC_ISR register. |
| [2] | [[ADC12_Common_ADC_CSR.EOC_MST|EOC_MST]] | read-only | End of regular conversion of the master ADC This bit is a copy of the EOC bit in the corresponding ADC_ISR register. |
| [1] | [[ADC12_Common_ADC_CSR.EOSMP_MST|EOSMP_MST]] | read-only | End of Sampling phase flag of the master ADC This bit is a copy of the EOSMP bit in the corresponding ADC_ISR register. |
| [0] | [[ADC12_Common_ADC_CSR.ADRDY_MST|ADRDY_MST]] | read-only | Master ADC ready This bit is a copy of the ADRDY bit in the corresponding ADC_ISR register. |

## Related
- [[STM32L412 ADC12_Common]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
