---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 4de2d9d13188
---
# ADC12_Common_ADC_CDR

**ADC common regular data register for dual mode**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC12_Common|ADC12_Common]] |
| Offset | `0x00C` |
| Address | ADC12_Common: `0x5004030C` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[ADC12_Common_ADC_CDR.RDATA_SLV|RDATA_SLV]] | read-only | Regular data of the slave ADC In dual mode, these bits contain the regular data of the slave ADC. Refer to Section 16.4.32: Dual ADC modes. The data alignment is applied as described in Section : Data register, data alignment and offset (ADC_DR, OFFSETy, OFFSETy_CH, ALIGN)) |
| [15:0] | [[ADC12_Common_ADC_CDR.RDATA_MST|RDATA_MST]] | read-only | Regular data of the master ADC. In dual mode, these bits contain the regular data of the master ADC. Refer to Section 16.4.32: Dual ADC modes. The data alignment is applied as described in Section : Data register, data alignment and offset (ADC_DR, OFFSETy, OFFSETy_CH, ALIGN)) In MDMA = 11 mode, bits 15:8 contains SLV_ADC_DR[7:0], bits 7:0 contains MST_ADC_DR[7:0]. |

## Related
- [[STM32L412 ADC12_Common]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
