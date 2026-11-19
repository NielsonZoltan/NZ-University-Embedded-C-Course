---
tags: [reference, function, ll, module-adc]
status: stub
gen: 8ce2c1843ed8
---
# LL_ADC_SetAnalogWDMonitChannels

**Set ADC analog watchdog monitored channels: a single channel, multiple channels or all channels, on ADC groups regular and-or injected.**

```c
void LL_ADC_SetAnalogWDMonitChannels(ADC_TypeDef *ADCx, uint32_t AWDy, uint32_t AWDChannelGroup);
```

## Parameters
- `ADCx`: ADC instance
- `AWDy`: This parameter can be one of the following values: LL_ADC_AWD1 LL_ADC_AWD2 LL_ADC_AWD3
- `AWDChannelGroup`: This parameter can be one of the following values: LL_ADC_AWD_DISABLE LL_ADC_AWD_ALL_CHANNELS_REG (0) LL_ADC_AWD_ALL_CHANNELS_INJ (0) LL_ADC_AWD_ALL_CHANNELS_REG_INJ LL_ADC_AWD_CHANNEL_0_REG (0) LL_ADC_AWD_CHANNEL_0_INJ (0) LL_ADC_AWD_CHANNEL_0_REG_INJ LL_ADC_AWD_CHANNEL_1_REG (0) LL_ADC_AWD_CHANNEL_1_INJ (0) LL_ADC_AWD_CHANNEL_1_REG_INJ LL_ADC_AWD_CHANNEL_2_REG (0) LL_ADC_AWD_CHANNEL_2_INJ (0) LL_ADC_AWD_CHANNEL_2_REG_INJ LL_ADC_AWD_CHANNEL_3_REG (0) LL_ADC_AWD_CHANNEL_3_INJ (0) LL_ADC_AWD_CHANNEL_3_REG_INJ LL_ADC_AWD_CHANNEL_4_REG (0) LL_ADC_AWD_CHANNEL_4_INJ (0) LL_ADC_AWD_CHANNEL_4_REG_INJ LL_ADC_AWD_CHANNEL_5_REG (0) LL_ADC_AWD_CHANNEL_5_INJ (0) LL_ADC_AWD_CHANNEL_5_REG_INJ LL_ADC_AWD_CHANNEL_6_REG (0) LL_ADC_AWD_CHANNEL_6_INJ (0) LL_ADC_AWD_CHANNEL_6_REG_INJ LL_ADC_AWD_CHANNEL_7_REG (0) LL_ADC_AWD_CHANNEL_7_INJ (0) LL_ADC_AWD_CHANNEL_7_REG_INJ LL_ADC_AWD_CHANNEL_8_REG (0) LL_ADC_AWD_CHANNEL_8_INJ (0) LL_ADC_AWD_CHANNEL_8_REG_INJ LL_ADC_AWD_CHANNEL_9_REG (0) LL_ADC_AWD_CHANNEL_9_INJ (0) LL_ADC_AWD_CHANNEL_9_REG_INJ LL_ADC_AWD_CHANNEL_10_REG (0) LL_ADC_AWD_CHANNEL_10_INJ (0) LL_ADC_AWD_CHANNEL_10_REG_INJ LL_ADC_AWD_CHANNEL_11_REG (0) LL_ADC_AWD_CHANNEL_11_INJ (0) LL_ADC_AWD_CHANNEL_11_REG_INJ LL_ADC_AWD_CHANNEL_12_REG (0) LL_ADC_AWD_CHANNEL_12_INJ (0) LL_ADC_AWD_CHANNEL_12_REG_INJ LL_ADC_AWD_CHANNEL_13_REG (0) LL_ADC_AWD_CHANNEL_13_INJ (0) LL_ADC_AWD_CHANNEL_13_REG_INJ LL_ADC_AWD_CHANNEL_14_REG (0) LL_ADC_AWD_CHANNEL_14_INJ (0) LL_ADC_AWD_CHANNEL_14_REG_INJ LL_ADC_AWD_CHANNEL_15_REG (0) LL_ADC_AWD_CHANNEL_15_INJ (0) LL_ADC_AWD_CHANNEL_15_REG_INJ LL_ADC_AWD_CHANNEL_16_REG (0) LL_ADC_AWD_CHANNEL_16_INJ (0) LL_ADC_AWD_CHANNEL_16_REG_INJ LL_ADC_AWD_CHANNEL_17_REG (0) LL_ADC_AWD_CHANNEL_17_INJ (0) LL_ADC_AWD_CHANNEL_17_REG_INJ LL_ADC_AWD_CHANNEL_18_REG (0) LL_ADC_AWD_CHANNEL_18_INJ (0) LL_ADC_AWD_CHANNEL_18_REG_INJ LL_ADC_AWD_CH_VREFINT_REG (0)(1) LL_ADC_AWD_CH_VREFINT_INJ (0)(1) LL_ADC_AWD_CH_VREFINT_REG_INJ (1) LL_ADC_AWD_CH_TEMPSENSOR_REG (0)(4) LL_ADC_AWD_CH_TEMPSENSOR_INJ (0)(4) LL_ADC_AWD_CH_TEMPSENSOR_REG_INJ (4) LL_ADC_AWD_CH_VBAT_REG (0)(4) LL_ADC_AWD_CH_VBAT_INJ (0)(4) LL_ADC_AWD_CH_VBAT_REG_INJ (4) LL_ADC_AWD_CH_DAC1CH1_REG (0)(2)(5) LL_ADC_AWD_CH_DAC1CH1_INJ (0)(2)(5) LL_ADC_AWD_CH_DAC1CH1_REG_INJ (2)(5) LL_ADC_AWD_CH_DAC1CH2_REG (0)(2)(5) LL_ADC_AWD_CH_DAC1CH2_INJ (0)(2)(5) LL_ADC_AWD_CH_DAC1CH2_REG_INJ (2)(5) LL_ADC_AWD_CH_DAC1CH1_ADC2_REG (0)(2)(6) LL_ADC_AWD_CH_DAC1CH1_ADC2_INJ (0)(2)(6) LL_ADC_AWD_CH_DAC1CH1_ADC2_REG_INJ (2)(6) LL_ADC_AWD_CH_DAC1CH2_ADC2_REG (0)(2)(6) LL_ADC_AWD_CH_DAC1CH2_ADC2_INJ (0)(2)(6) LL_ADC_AWD_CH_DAC1CH2_ADC2_REG_INJ (2)(6) LL_ADC_AWD_CH_DAC1CH1_ADC3_REG (0)(3)(6) LL_ADC_AWD_CH_DAC1CH1_ADC3_INJ (0)(3)(6) LL_ADC_AWD_CH_DAC1CH1_ADC3_REG_INJ (3)(6) LL_ADC_AWD_CH_DAC1CH2_ADC3_REG (0)(3)(6) LL_ADC_AWD_CH_DAC1CH2_ADC3_INJ (0)(3)(6) LL_ADC_AWD_CH_DAC1CH2_ADC3_REG_INJ (3)(6) (0) On STM32L4, parameter available only on analog watchdog number: AWD1.\n (1) On STM32L4, parameter available only on ADC instance: ADC1.\n (2) On STM32L4, parameter available only on ADC instance: ADC2.\n (3) On STM32L4, parameter available only on ADC instance: ADC3.\n (4) On STM32L4, parameter available only on ADC instances: ADC1, ADC3. (5) On STM32L4, parameter available on devices with only 1 ADC instance.\n (6) On STM32L4, parameter available on devices with several ADC instances.

## Returns
None

## Notes from ST
- Once monitored channels are selected, analog watchdog is enabled.
- In case of need to define a single channel to monitor with analog watchdog from sequencer channel definition, use helper macro @ref __LL_ADC_ANALOGWD_CHANNEL_GROUP().
- On this STM32 series, there are 2 kinds of analog watchdog instance: - AWD standard (instance AWD1): - channels monitored: can monitor 1 channel or all channels. - groups monitored: ADC groups regular and-or injected. - resolution: resolution is not limited (corresponds to ADC resolution configured). - AWD flexible (instances AWD2, AWD3): - channels monitored: flexible on channels monitored, selection is channel wise, from from 1 to all channels. Specificity of this analog watchdog: Multiple channels can be selected. For example: (LL_ADC_AWD_CHANNEL4_REG_INJ | LL_ADC_AWD_CHANNEL5_REG_INJ | ...) - groups monitored: not selection possible (monitoring on both groups regular and injected). Channels selected are monitored on groups regular and injected: LL_ADC_AWD_CHANNELxx_REG_INJ (do not use parameters LL_ADC_AWD_CHANNELxx_REG and LL_ADC_AWD_CHANNELxx_INJ) - resolution: resolution is limited to 8 bits: if ADC resolution is 12 bits the 4 LSB are ignored, if ADC resolution is 10 bits the 2 LSB are ignored.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `AWD3CR` `AWD3CH`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
