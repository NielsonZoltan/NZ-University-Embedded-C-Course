---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 8811576ce403
---
# LPTIM1_CFGR

**Configuration Register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x00C` |
| Address | LPTIM1: `0x40007C0C`, LPTIM2: `0x4000940C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPTIM1->CFGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [24] | [[LPTIM1_CFGR.ENC|ENC]] | read-write | Encoder mode enable |
| [23] | [[LPTIM1_CFGR.COUNTMODE|COUNTMODE]] | read-write | counter mode enabled |
| [22] | [[LPTIM1_CFGR.PRELOAD|PRELOAD]] | read-write | Registers update mode |
| [21] | [[LPTIM1_CFGR.WAVPOL|WAVPOL]] | read-write | Waveform shape polarity |
| [20] | [[LPTIM1_CFGR.WAVE|WAVE]] | read-write | Waveform shape |
| [19] | [[LPTIM1_CFGR.TIMOUT|TIMOUT]] | read-write | Timeout enable |
| [18:17] | [[LPTIM1_CFGR.TRIGEN|TRIGEN]] | read-write | Trigger enable and polarity |
| [15:13] | [[LPTIM1_CFGR.TRIGSEL|TRIGSEL]] | read-write | Trigger selector |
| [11:9] | [[LPTIM1_CFGR.PRESC|PRESC]] | read-write | Clock prescaler |
| [7:6] | [[LPTIM1_CFGR.TRGFLT|TRGFLT]] | read-write | Configurable digital filter for trigger |
| [4:3] | [[LPTIM1_CFGR.CKFLT|CKFLT]] | read-write | Configurable digital filter for external clock |
| [2:1] | [[LPTIM1_CFGR.CKPOL|CKPOL]] | read-write | Clock Polarity |
| [0] | [[LPTIM1_CFGR.CKSEL|CKSEL]] | read-write | Clock selector |

## Driver functions that use it
[[LL_LPTIM_ConfigClock]], [[LL_LPTIM_ConfigOutput]], [[LL_LPTIM_ConfigTrigger]], [[LL_LPTIM_DisableEncoderMode]], [[LL_LPTIM_DisableTimeout]], [[LL_LPTIM_EnableEncoderMode]], [[LL_LPTIM_EnableTimeout]], [[LL_LPTIM_GetClockFilter]], [[LL_LPTIM_GetClockPolarity]], [[LL_LPTIM_GetClockSource]], [[LL_LPTIM_GetCounterMode]], [[LL_LPTIM_GetEncoderMode]], [[LL_LPTIM_GetPolarity]], [[LL_LPTIM_GetPrescaler]], [[LL_LPTIM_GetTriggerFilter]], [[LL_LPTIM_GetTriggerPolarity]], [[LL_LPTIM_GetTriggerSource]], [[LL_LPTIM_GetUpdateMode]], [[LL_LPTIM_GetWaveform]], [[LL_LPTIM_IsEnabledEncoderMode]], [[LL_LPTIM_IsEnabledTimeout]], [[LL_LPTIM_SetClockSource]], [[LL_LPTIM_SetCounterMode]], [[LL_LPTIM_SetEncoderMode]], [[LL_LPTIM_SetPolarity]], [[LL_LPTIM_SetPrescaler]], [[LL_LPTIM_SetUpdateMode]], [[LL_LPTIM_SetWaveform]], [[LL_LPTIM_TrigSw]]

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
