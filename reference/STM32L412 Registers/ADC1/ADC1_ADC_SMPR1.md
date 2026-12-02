---
tags: [reference, register, stm32l412, adc]
status: stub
gen: 7b758b14274a
---
# ADC1_ADC_SMPR1

**ADC sample time register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x014` |
| Address | ADC1: `0x50040014`, ADC2: `0x50040114` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[ADC1_ADC_SMPR1.SMPPLUS|SMPPLUS]] | read-write | Addition of one clock cycle to the sampling time To make sure no conversion is ongoing, the software is allowed to write this bit only when ADSTART= 0 and JADSTART= 0. |
| [29:27] | [[ADC1_ADC_SMPR1.SMP9|SMP9]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [26:24] | [[ADC1_ADC_SMPR1.SMP8|SMP8]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [23:21] | [[ADC1_ADC_SMPR1.SMP7|SMP7]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [20:18] | [[ADC1_ADC_SMPR1.SMP6|SMP6]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [17:15] | [[ADC1_ADC_SMPR1.SMP5|SMP5]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [14:12] | [[ADC1_ADC_SMPR1.SMP4|SMP4]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [11:9] | [[ADC1_ADC_SMPR1.SMP3|SMP3]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [8:6] | [[ADC1_ADC_SMPR1.SMP2|SMP2]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [5:3] | [[ADC1_ADC_SMPR1.SMP1|SMP1]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |
| [2:0] | [[ADC1_ADC_SMPR1.SMP0|SMP0]] | read-write | Channel x sampling time selection (x = 9 to 0) These bits are written by software to select the sampling time individually for each channel. During sample cycles, the channel selection bits must remain unchanged. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically. Keep the corresponding SMPx[2:0] setting to the reset value. |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
