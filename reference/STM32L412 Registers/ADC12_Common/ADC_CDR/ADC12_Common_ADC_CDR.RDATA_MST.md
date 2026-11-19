---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 9018a546a79a
---
# ADC12_Common_ADC_CDR.RDATA_MST

**Regular data of the master ADC. In dual mode, these bits contain the regular data of the master ADC. Refer to Section 16.4.32: Dual ADC modes. The data alignment is applied as described in Section : Data register, data alignment and offset (ADC_DR, OFFSETy, OFFSETy_CH, ALIGN)) In MDMA = 11 mode, bits 15:8 contains SLV_ADC_DR[7:0], bits 7:0 contains MST_ADC_DR[7:0].**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CDR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |

## Related
- [[ADC12_Common_ADC_CDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
