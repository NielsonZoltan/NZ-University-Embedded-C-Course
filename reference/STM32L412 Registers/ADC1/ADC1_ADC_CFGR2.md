---
tags: [reference, register, stm32l412, adc]
status: stub
gen: bd8a0f1657f2
---
# ADC1_ADC_CFGR2

**ADC configuration register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 ADC1|ADC1]] |
| Offset | `0x010` |
| Address | ADC1: `0x50040010`, ADC2: `0x50040110` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[ADC1_ADC_CFGR2.ROVSM|ROVSM]] | read-write | Regular Oversampling mode This bit is set and cleared by software to select the regular oversampling mode. Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no conversion is ongoing). |
| [9] | [[ADC1_ADC_CFGR2.TROVS|TROVS]] | read-write | Triggered Regular Oversampling This bit is set and cleared by software to enable triggered oversampling Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no conversion is ongoing). |
| [8:5] | [[ADC1_ADC_CFGR2.OVSS|OVSS]] | read-write | Oversampling shift This bitfield is set and cleared by software to define the right shifting applied to the raw oversampling result. Other codes reserved Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no conversion is ongoing). |
| [4:2] | [[ADC1_ADC_CFGR2.OVSR|OVSR]] | read-write | Oversampling ratio This bitfield is set and cleared by software to define the oversampling ratio. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no conversion is ongoing). |
| [1] | [[ADC1_ADC_CFGR2.JOVSE|JOVSE]] | read-write | Injected Oversampling Enable This bit is set and cleared by software to enable injected oversampling. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing) |
| [0] | [[ADC1_ADC_CFGR2.ROVSE|ROVSE]] | read-write | Regular Oversampling Enable This bit is set and cleared by software to enable regular oversampling. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing) |

## Related
- [[STM32L412 ADC1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
