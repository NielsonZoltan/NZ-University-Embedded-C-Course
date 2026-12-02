---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 4e625292374b
---
# ADC1_ADC_SMPR2

**ADC sample time register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x018` |
| Address | ADC1: `0x50040018`, ADC2: `0x50040118` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [26:24] | [[ADC1_ADC_SMPR2.SMP18|SMP18]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [23:21] | [[ADC1_ADC_SMPR2.SMP17|SMP17]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [20:18] | [[ADC1_ADC_SMPR2.SMP16|SMP16]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [17:15] | [[ADC1_ADC_SMPR2.SMP15|SMP15]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [14:12] | [[ADC1_ADC_SMPR2.SMP14|SMP14]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [11:9] | [[ADC1_ADC_SMPR2.SMP13|SMP13]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [8:6] | [[ADC1_ADC_SMPR2.SMP12|SMP12]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [5:3] | [[ADC1_ADC_SMPR2.SMP11|SMP11]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [2:0] | [[ADC1_ADC_SMPR2.SMP10|SMP10]] | read-write | Channel x sampling time selection (x = 18 to 10) These bits are written by software to select the sampling time individually for each channel. During sampling cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
