---
tags: [reference, index, ll, module-adc]
status: stub
gen: 963f3f0d024c
---
# LL ADC Driver

ST's thin, register-level **LL** (low-layer) driver for ADC. Source files: `stm32l4xx_ll_adc*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_ADC_ClearFlag_ADRDY]] | Clear flag ADC ready. |
| [[LL_ADC_ClearFlag_AWD1]] | Clear flag ADC analog watchdog 1. |
| [[LL_ADC_ClearFlag_AWD2]] | Clear flag ADC analog watchdog 2. |
| [[LL_ADC_ClearFlag_AWD3]] | Clear flag ADC analog watchdog 3. |
| [[LL_ADC_ClearFlag_EOC]] | Clear flag ADC group regular end of unitary conversion. |
| [[LL_ADC_ClearFlag_EOS]] | Clear flag ADC group regular end of sequence conversions. |
| [[LL_ADC_ClearFlag_EOSMP]] | Clear flag ADC group regular end of sampling phase. |
| [[LL_ADC_ClearFlag_JEOC]] | Clear flag ADC group injected end of unitary conversion. |
| [[LL_ADC_ClearFlag_JEOS]] | Clear flag ADC group injected end of sequence conversions. |
| [[LL_ADC_ClearFlag_JQOVF]] | Clear flag ADC group injected contexts queue overflow. |
| [[LL_ADC_ClearFlag_OVR]] | Clear flag ADC group regular overrun. |
| [[LL_ADC_CommonDeInit]] | De-initialize registers of all ADC instances belonging to the same ADC common instance to their default reset values. |
| [[LL_ADC_CommonInit]] | Initialize some features of ADC common parameters (all ADC instances belonging to the same ADC common instance) and multimode (for devices with several ADC instances available). |
| [[LL_ADC_CommonStructInit]] | Set each @ref LL_ADC_CommonInitTypeDef field to default value. |
| [[LL_ADC_ConfigAnalogWDThresholds]] | Set ADC analog watchdog thresholds value of both thresholds high and low. |
| [[LL_ADC_ConfigOverSamplingRatioShift]] | Set ADC oversampling (impacting both ADC groups regular and injected) |
| [[LL_ADC_DeInit]] | De-initialize registers of the selected ADC instance to their default reset values. |
| [[LL_ADC_Disable]] | Disable the selected ADC instance. |
| [[LL_ADC_DisableDeepPowerDown]] | Disable ADC deep power down mode. |
| [[LL_ADC_DisableIT_ADRDY]] | Disable interruption ADC ready. |
| [[LL_ADC_DisableIT_AWD1]] | Disable interruption ADC analog watchdog 1. |
| [[LL_ADC_DisableIT_AWD2]] | Disable interruption ADC analog watchdog 2. |
| [[LL_ADC_DisableIT_AWD3]] | Disable interruption ADC analog watchdog 3. |
| [[LL_ADC_DisableIT_EOC]] | Disable interruption ADC group regular end of unitary conversion. |
| [[LL_ADC_DisableIT_EOS]] | Disable interruption ADC group regular end of sequence conversions. |
| [[LL_ADC_DisableIT_EOSMP]] | Disable interruption ADC group regular end of sampling. |
| [[LL_ADC_DisableIT_JEOC]] | Disable interruption ADC group regular end of unitary conversion. |
| [[LL_ADC_DisableIT_JEOS]] | Disable interruption ADC group injected end of sequence conversions. |
| [[LL_ADC_DisableIT_JQOVF]] | Disable interruption ADC group injected context queue overflow. |
| [[LL_ADC_DisableIT_OVR]] | Disable interruption ADC group regular overrun. |
| [[LL_ADC_DisableInternalRegulator]] | Disable ADC internal voltage regulator. |
| [[LL_ADC_Enable]] | Enable the selected ADC instance. |
| [[LL_ADC_EnableDeepPowerDown]] | Put ADC instance in deep power down state. |
| [[LL_ADC_EnableIT_ADRDY]] | Enable ADC ready. |
| [[LL_ADC_EnableIT_AWD1]] | Enable interruption ADC analog watchdog 1. |
| [[LL_ADC_EnableIT_AWD2]] | Enable interruption ADC analog watchdog 2. |
| [[LL_ADC_EnableIT_AWD3]] | Enable interruption ADC analog watchdog 3. |
| [[LL_ADC_EnableIT_EOC]] | Enable interruption ADC group regular end of unitary conversion. |
| [[LL_ADC_EnableIT_EOS]] | Enable interruption ADC group regular end of sequence conversions. |
| [[LL_ADC_EnableIT_EOSMP]] | Enable interruption ADC group regular end of sampling. |
| [[LL_ADC_EnableIT_JEOC]] | Enable interruption ADC group injected end of unitary conversion. |
| [[LL_ADC_EnableIT_JEOS]] | Enable interruption ADC group injected end of sequence conversions. |
| [[LL_ADC_EnableIT_JQOVF]] | Enable interruption ADC group injected context queue overflow. |
| [[LL_ADC_EnableIT_OVR]] | Enable ADC group regular interruption overrun. |
| [[LL_ADC_EnableInternalRegulator]] | Enable ADC instance internal voltage regulator. |
| [[LL_ADC_GetAnalogWDMonitChannels]] | Get ADC analog watchdog monitored channel. |
| [[LL_ADC_GetAnalogWDThresholds]] | Get ADC analog watchdog threshold value of threshold high, threshold low or raw data with ADC thresholds high and low concatenated. |
| [[LL_ADC_GetCalibrationFactor]] | Get ADC calibration factor in the mode single-ended or differential (for devices with differential mode available). |
| [[LL_ADC_GetChannelSamplingTime]] | Get sampling time of the selected ADC channel Unit: ADC clock cycles. |
| [[LL_ADC_GetChannelSingleDiff]] | Get mode single-ended or differential input of the selected ADC channel. |
| [[LL_ADC_GetCommonClock]] | Get parameter common to several ADC: Clock source and prescaler. |
| [[LL_ADC_GetCommonPathInternalCh]] | Get parameter common to several ADC: measurement path to internal channels (VrefInt, temperature sensor, ...). |
| [[LL_ADC_GetDataAlignment]] | Get ADC conversion data alignment. |
| [[LL_ADC_GetLowPowerMode]] | Get ADC low power mode: |
| [[LL_ADC_GetMultiDMATransfer]] | Get ADC multimode conversion data transfer: no transfer or transfer by DMA. |
| [[LL_ADC_GetMultiTwoSamplingDelay]] | Get ADC multimode delay between 2 sampling phases. |
| [[LL_ADC_GetMultimode]] | Get ADC multimode configuration to operate in independent mode or multimode (for devices with several ADC instances). |
| [[LL_ADC_GetOffsetChannel]] | Get for the ADC selected offset instance 1, 2, 3 or 4: Channel to which the offset programmed will be applied (independently of channel mapped on ADC group regular or group injected) |
| [[LL_ADC_GetOffsetLevel]] | Get for the ADC selected offset instance 1, 2, 3 or 4: Offset level (offset to be subtracted from the raw converted data). |
| [[LL_ADC_GetOffsetState]] | Get for the ADC selected offset instance 1, 2, 3 or 4: offset state disabled or enabled. |
| [[LL_ADC_GetOverSamplingDiscont]] | Get ADC oversampling discontinuous mode (triggered mode) on the selected ADC group. |
| [[LL_ADC_GetOverSamplingRatio]] | Get ADC oversampling ratio (impacting both ADC groups regular and injected) |
| [[LL_ADC_GetOverSamplingScope]] | Get ADC oversampling scope: ADC groups regular and-or injected (availability of ADC group injected depends on STM32 series). |
| [[LL_ADC_GetOverSamplingShift]] | Get ADC oversampling shift (impacting both ADC groups regular and injected) |
| [[LL_ADC_GetResolution]] | Get ADC resolution. Refer to reference manual for alignments formats dependencies to ADC resolutions. |
| [[LL_ADC_GetSamplingTimeCommonConfig]] | Get ADC sampling time common configuration impacting settings of sampling time channel wise. |
| [[LL_ADC_INJ_ConfigQueueContext]] | Set one context on ADC group injected that will be checked in contexts queue. |
| [[LL_ADC_INJ_GetQueueMode]] | Get ADC group injected context queue mode. |
| [[LL_ADC_INJ_GetSequencerDiscont]] | Get ADC group injected sequencer discontinuous mode: sequence subdivided and scan conversions interrupted every selected number of ranks. |
| [[LL_ADC_INJ_GetSequencerLength]] | Get ADC group injected sequencer length and scan direction. |
| [[LL_ADC_INJ_GetSequencerRanks]] | Get ADC group injected sequence: channel on the selected sequence rank. |
| [[LL_ADC_INJ_GetTrigAuto]] | Get ADC group injected conversion trigger: independent or from ADC group regular. |
| [[LL_ADC_INJ_GetTriggerEdge]] | Get ADC group injected conversion trigger polarity. Applicable only for trigger source set to external trigger. |
| [[LL_ADC_INJ_GetTriggerSource]] | Get ADC group injected conversion trigger source: internal (SW start) or from external peripheral (timer event, external interrupt line). |
| [[LL_ADC_INJ_Init]] | Initialize some features of ADC group injected. |
| [[LL_ADC_INJ_IsConversionOngoing]] | Get ADC group injected conversion state. |
| [[LL_ADC_INJ_IsStopConversionOngoing]] | Get ADC group injected command of conversion stop state |
| [[LL_ADC_INJ_IsTriggerSourceSWStart]] | Get ADC group injected conversion trigger source internal (SW start) or external |
| [[LL_ADC_INJ_ReadConversionData10]] | Get ADC group injected conversion data, range fit for ADC resolution 10 bits. |
| [[LL_ADC_INJ_ReadConversionData12]] | Get ADC group injected conversion data, range fit for ADC resolution 12 bits. |
| [[LL_ADC_INJ_ReadConversionData32]] | Get ADC group injected conversion data, range fit for all ADC configurations: all ADC resolutions and all oversampling increased data width (for devices with feature oversampling). |
| [[LL_ADC_INJ_ReadConversionData6]] | Get ADC group injected conversion data, range fit for ADC resolution 6 bits. |
| [[LL_ADC_INJ_ReadConversionData8]] | Get ADC group injected conversion data, range fit for ADC resolution 8 bits. |
| [[LL_ADC_INJ_SetQueueMode]] | Set ADC group injected contexts queue mode. |
| [[LL_ADC_INJ_SetSequencerDiscont]] | Set ADC group injected sequencer discontinuous mode: sequence subdivided and scan conversions interrupted every selected number of ranks. |
| [[LL_ADC_INJ_SetSequencerLength]] | Set ADC group injected sequencer length and scan direction. |
| [[LL_ADC_INJ_SetSequencerRanks]] | Set ADC group injected sequence: channel on the selected sequence rank. |
| [[LL_ADC_INJ_SetTrigAuto]] | Set ADC group injected conversion trigger: independent or from ADC group regular. |
| [[LL_ADC_INJ_SetTriggerEdge]] | Set ADC group injected conversion trigger polarity. Applicable only for trigger source set to external trigger. |
| [[LL_ADC_INJ_SetTriggerSource]] | Set ADC group injected conversion trigger source: internal (SW start) or from external peripheral (timer event, external interrupt line). |
| [[LL_ADC_INJ_StartConversion]] | Start ADC group injected conversion. |
| [[LL_ADC_INJ_StopConversion]] | Stop ADC group injected conversion. |
| [[LL_ADC_INJ_StructInit]] | Set each @ref LL_ADC_INJ_InitTypeDef field to default value. |
| [[LL_ADC_Init]] | Initialize some features of ADC instance. |
| [[LL_ADC_IsActiveFlag_ADRDY]] | Get flag ADC ready. |
| [[LL_ADC_IsActiveFlag_AWD1]] | Get flag ADC analog watchdog 1 flag |
| [[LL_ADC_IsActiveFlag_AWD2]] | Get flag ADC analog watchdog 2. |
| [[LL_ADC_IsActiveFlag_AWD3]] | Get flag ADC analog watchdog 3. |
| [[LL_ADC_IsActiveFlag_EOC]] | Get flag ADC group regular end of unitary conversion. |
| [[LL_ADC_IsActiveFlag_EOS]] | Get flag ADC group regular end of sequence conversions. |
| [[LL_ADC_IsActiveFlag_EOSMP]] | Get flag ADC group regular end of sampling phase. |
| [[LL_ADC_IsActiveFlag_JEOC]] | Get flag ADC group injected end of unitary conversion. |
| [[LL_ADC_IsActiveFlag_JEOS]] | Get flag ADC group injected end of sequence conversions. |
| [[LL_ADC_IsActiveFlag_JQOVF]] | Get flag ADC group injected contexts queue overflow. |
| [[LL_ADC_IsActiveFlag_MST_ADRDY]] | Get flag multimode ADC ready of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_AWD1]] | Get flag multimode ADC analog watchdog 1 of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_AWD2]] | Get flag multimode ADC analog watchdog 2 of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_AWD3]] | Get flag multimode ADC analog watchdog 3 of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_EOC]] | Get flag multimode ADC group regular end of unitary conversion of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_EOS]] | Get flag multimode ADC group regular end of sequence conversions of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_EOSMP]] | Get flag multimode ADC group regular end of sampling of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_JEOC]] | Get flag multimode ADC group injected end of unitary conversion of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_JEOS]] | Get flag multimode ADC group injected end of sequence conversions of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_JQOVF]] | Get flag multimode ADC group injected context queue overflow of the ADC master. |
| [[LL_ADC_IsActiveFlag_MST_OVR]] | Get flag multimode ADC group regular overrun of the ADC master. |
| [[LL_ADC_IsActiveFlag_OVR]] | Get flag ADC group regular overrun. |
| [[LL_ADC_IsActiveFlag_SLV_ADRDY]] | Get flag multimode ADC ready of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_AWD1]] | Get flag multimode analog watchdog 1 of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_AWD2]] | Get flag multimode ADC analog watchdog 2 of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_AWD3]] | Get flag multimode ADC analog watchdog 3 of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_EOC]] | Get flag multimode ADC group regular end of unitary conversion of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_EOS]] | Get flag multimode ADC group regular end of sequence conversions of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_EOSMP]] | Get flag multimode ADC group regular end of sampling of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_JEOC]] | Get flag multimode ADC group injected end of unitary conversion of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_JEOS]] | Get flag multimode ADC group injected end of sequence conversions of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_JQOVF]] | Get flag multimode ADC group injected context queue overflow of the ADC slave. |
| [[LL_ADC_IsActiveFlag_SLV_OVR]] | Get flag multimode ADC group regular overrun of the ADC slave. |
| [[LL_ADC_IsCalibrationOnGoing]] | Get ADC calibration state. |
| [[LL_ADC_IsDeepPowerDownEnabled]] | Get the selected ADC instance deep power down state. |
| [[LL_ADC_IsDisableOngoing]] | Get the selected ADC instance disable state. |
| [[LL_ADC_IsEnabled]] | Get the selected ADC instance enable state. |
| [[LL_ADC_IsEnabledIT_ADRDY]] | Get state of interruption ADC ready (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_AWD1]] | Get state of interruption ADC analog watchdog 1 (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_AWD2]] | Get state of interruption Get ADC analog watchdog 2 (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_AWD3]] | Get state of interruption Get ADC analog watchdog 3 (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_EOC]] | Get state of interruption ADC group regular end of unitary conversion (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_EOS]] | Get state of interruption ADC group regular end of sequence conversions (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_EOSMP]] | Get state of interruption ADC group regular end of sampling (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_JEOC]] | Get state of interruption ADC group injected end of unitary conversion (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_JEOS]] | Get state of interruption ADC group injected end of sequence conversions (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_JQOVF]] | Get state of interruption ADC group injected context queue overflow interrupt state (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsEnabledIT_OVR]] | Get state of interruption ADC group regular overrun (0: interrupt disabled, 1: interrupt enabled). |
| [[LL_ADC_IsInternalRegulatorEnabled]] | Get the selected ADC instance internal voltage regulator state. |
| [[LL_ADC_REG_GetContinuousMode]] | Get ADC continuous conversion mode on ADC group regular. |
| [[LL_ADC_REG_GetDFSDMTransfer]] | Get ADC group regular conversion data transfer to DFSDM. |
| [[LL_ADC_REG_GetDMATransfer]] | Get ADC group regular conversion data transfer: no transfer or transfer by DMA, and DMA requests mode. |
| [[LL_ADC_REG_GetOverrun]] | Get ADC group regular behavior in case of overrun: data preserved or overwritten. |
| [[LL_ADC_REG_GetSequencerDiscont]] | Get ADC group regular sequencer discontinuous mode: sequence subdivided and scan conversions interrupted every selected number of ranks. |
| [[LL_ADC_REG_GetSequencerLength]] | Get ADC group regular sequencer length and scan direction. |
| [[LL_ADC_REG_GetSequencerRanks]] | Get ADC group regular sequence: channel on the selected scan sequence rank. |
| [[LL_ADC_REG_GetTriggerEdge]] | Get ADC group regular conversion trigger polarity. |
| [[LL_ADC_REG_GetTriggerSource]] | Get ADC group regular conversion trigger source: internal (SW start) or from external peripheral (timer event, external interrupt line). |
| [[LL_ADC_REG_Init]] | Initialize some features of ADC group regular. |
| [[LL_ADC_REG_IsConversionOngoing]] | Get ADC group regular conversion state. |
| [[LL_ADC_REG_IsStopConversionOngoing]] | Get ADC group regular command of conversion stop state |
| [[LL_ADC_REG_IsTriggerSourceSWStart]] | Get ADC group regular conversion trigger source internal (SW start) or external. |
| [[LL_ADC_REG_ReadConversionData10]] | Get ADC group regular conversion data, range fit for ADC resolution 10 bits. |
| [[LL_ADC_REG_ReadConversionData12]] | Get ADC group regular conversion data, range fit for ADC resolution 12 bits. |
| [[LL_ADC_REG_ReadConversionData32]] | Get ADC group regular conversion data, range fit for all ADC configurations: all ADC resolutions and all oversampling increased data width (for devices with feature oversampling). |
| [[LL_ADC_REG_ReadConversionData6]] | Get ADC group regular conversion data, range fit for ADC resolution 6 bits. |
| [[LL_ADC_REG_ReadConversionData8]] | Get ADC group regular conversion data, range fit for ADC resolution 8 bits. |
| [[LL_ADC_REG_ReadMultiConversionData32]] | Get ADC multimode conversion data of ADC master, ADC slave or raw data with ADC master and slave concatenated. |
| [[LL_ADC_REG_SetContinuousMode]] | Set ADC continuous conversion mode on ADC group regular. |
| [[LL_ADC_REG_SetDFSDMTransfer]] | Set ADC group regular conversion data transfer to DFSDM. |
| [[LL_ADC_REG_SetDMATransfer]] | Set ADC group regular conversion data transfer: no transfer or transfer by DMA, and DMA requests mode. |
| [[LL_ADC_REG_SetOverrun]] | Set ADC group regular behavior in case of overrun: data preserved or overwritten. |
| [[LL_ADC_REG_SetSequencerDiscont]] | Set ADC group regular sequencer discontinuous mode: sequence subdivided and scan conversions interrupted every selected number of ranks. |
| [[LL_ADC_REG_SetSequencerLength]] | Set ADC group regular sequencer length and scan direction. |
| [[LL_ADC_REG_SetSequencerRanks]] | Set ADC group regular sequence: channel on the selected scan sequence rank. |
| [[LL_ADC_REG_SetTriggerEdge]] | Set ADC group regular conversion trigger polarity. |
| [[LL_ADC_REG_SetTriggerSource]] | Set ADC group regular conversion trigger source: internal (SW start) or from external peripheral (timer event, external interrupt line). |
| [[LL_ADC_REG_StartConversion]] | Start ADC group regular conversion. |
| [[LL_ADC_REG_StopConversion]] | Stop ADC group regular conversion. |
| [[LL_ADC_REG_StructInit]] | Set each @ref LL_ADC_REG_InitTypeDef field to default value. |
| [[LL_ADC_SetAnalogWDMonitChannels]] | Set ADC analog watchdog monitored channels: a single channel, multiple channels or all channels, on ADC groups regular and-or injected. |
| [[LL_ADC_SetAnalogWDThresholds]] | Set ADC analog watchdog threshold value of threshold high or low. |
| [[LL_ADC_SetCalibrationFactor]] | Set ADC calibration factor in the mode single-ended or differential (for devices with differential mode available). |
| [[LL_ADC_SetChannelSamplingTime]] | Set sampling time of the selected ADC channel Unit: ADC clock cycles. |
| [[LL_ADC_SetChannelSingleDiff]] | Set mode single-ended or differential input of the selected ADC channel. |
| [[LL_ADC_SetCommonClock]] | Set parameter common to several ADC: Clock source and prescaler. |
| [[LL_ADC_SetCommonPathInternalCh]] | Set parameter common to several ADC: measurement path to internal channels (VrefInt, temperature sensor, ...). Configure all paths (overwrite current configuration). |
| [[LL_ADC_SetCommonPathInternalChAdd]] | Set parameter common to several ADC: measurement path to internal channels (VrefInt, temperature sensor, ...). Add paths to the current configuration. |
| [[LL_ADC_SetCommonPathInternalChRem]] | Set parameter common to several ADC: measurement path to internal channels (VrefInt, temperature sensor, ...). Remove paths to the current configuration. |
| [[LL_ADC_SetDataAlignment]] | Set ADC conversion data alignment. |
| [[LL_ADC_SetLowPowerMode]] | Set ADC low power mode. |
| [[LL_ADC_SetMultiDMATransfer]] | Set ADC multimode conversion data transfer: no transfer or transfer by DMA. |
| [[LL_ADC_SetMultiTwoSamplingDelay]] | Set ADC multimode delay between 2 sampling phases. |
| [[LL_ADC_SetMultimode]] | Set ADC multimode configuration to operate in independent mode or multimode (for devices with several ADC instances). |
| [[LL_ADC_SetOffset]] | Set ADC selected offset instance 1, 2, 3 or 4. |
| [[LL_ADC_SetOffsetState]] | Set for the ADC selected offset instance 1, 2, 3 or 4: force offset state disable or enable without modifying offset channel or offset value. |
| [[LL_ADC_SetOverSamplingDiscont]] | Set ADC oversampling discontinuous mode (triggered mode) on the selected ADC group. |
| [[LL_ADC_SetOverSamplingScope]] | Set ADC oversampling scope: ADC groups regular and-or injected (availability of ADC group injected depends on STM32 series). |
| [[LL_ADC_SetResolution]] | Set ADC resolution. Refer to reference manual for alignments formats dependencies to ADC resolutions. |
| [[LL_ADC_SetSamplingTimeCommonConfig]] | Set ADC sampling time common configuration impacting settings of sampling time channel wise. |
| [[LL_ADC_StartCalibration]] | Start ADC calibration in the mode single-ended or differential (for devices with differential mode available). |
| [[LL_ADC_StructInit]] | Set each @ref LL_ADC_InitTypeDef field to default value. |

## Related
- [[ADC]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
