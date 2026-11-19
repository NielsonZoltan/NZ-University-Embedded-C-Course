---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 7e1aa34a53a4
---
# ADC12_Common_ADC_CCR

**ADC common control register**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC12_Common|ADC12_Common]] |
| Offset | `0x008` |
| Address | ADC12_Common: `0x50040308` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [24] | [[ADC12_Common_ADC_CCR.CH18SEL|CH18SEL]] | read-write | CH18 selection This bit is set and cleared by software to control channel 18. |
| [23] | [[ADC12_Common_ADC_CCR.CH17SEL|CH17SEL]] | read-write | CH17 selection This bit is set and cleared by software to control channel 17. |
| [22] | [[ADC12_Common_ADC_CCR.VREFEN|VREFEN]] | read-write | V<sub>REFINT</sub> enable This bit is set and cleared by software to enable/disable the V<sub>REFINT</sub> channel. |
| [21:18] | [[ADC12_Common_ADC_CCR.PRESC|PRESC]] | read-write | ADC prescaler These bits are set and cleared by software to select the frequency of the clock to the ADC. The clock is common for all the ADCs. other: reserved Note: The software is allowed to write these bits only when the ADC is disabled (ADCAL = 0, JADSTART = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0). The ADC prescaler value is applied only when CKMODE[1:0] = 00. |
| [17:16] | [[ADC12_Common_ADC_CCR.CKMODE|CKMODE]] | read-write | ADC clock mode These bits are set and cleared by software to define the ADC clock scheme (which is common to both master and slave ADCs): In all synchronous clock modes, there is no jitter in the delay from a timer trigger to the start of a conversion. Note: The software is allowed to write these bits only when the ADCs are disabled (ADCAL = 0, JADSTART = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0). |
| [15:14] | [[ADC12_Common_ADC_CCR.MDMA|MDMA]] | read-write | Direct memory access mode for dual ADC mode This bitfield is set and cleared by software. Refer to the DMA controller section for more details. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [13] | [[ADC12_Common_ADC_CCR.DMACFG|DMACFG]] | read-write | DMA configuration (for dual ADC mode) This bit is set and cleared by software to select between two DMA modes of operation and is effective only when DMAEN = 1. For more details, refer to Section : Managing conversions using the DMA Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). |
| [11:8] | [[ADC12_Common_ADC_CCR.DELAY|DELAY]] | read-write | Delay between 2 sampling phases These bits are set and cleared by software. These bits are used in dual interleaved modes. Refer to Table 112 for the value of ADC resolution versus DELAY bits values. Note: The software is allowed to write these bits only when the ADCs are disabled (ADCAL = 0, JADSTART = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0). |
| [4:0] | [[ADC12_Common_ADC_CCR.DUAL|DUAL]] | read-write | Dual ADC mode selection These bits are written by software to select the operating mode. All the ADCs independent: 00001 to 01001: Dual mode, master and slave ADCs working together All other combinations are reserved and must not be programmed Note: The software is allowed to write these bits only when the ADCs are disabled (ADCAL = 0, JADSTART = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0). |

## Related
- [[STM32L412 ADC12_Common]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
