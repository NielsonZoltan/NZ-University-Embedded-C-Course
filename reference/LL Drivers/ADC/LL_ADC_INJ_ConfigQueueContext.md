---
tags: [reference, function, ll, module-adc]
status: stub
gen: 25f8e241c909
---
# LL_ADC_INJ_ConfigQueueContext

**Set one context on ADC group injected that will be checked in contexts queue.**

```c
void LL_ADC_INJ_ConfigQueueContext(ADC_TypeDef *ADCx, uint32_t TriggerSource, uint32_t ExternalTriggerEdge, uint32_t SequencerNbRanks, uint32_t Rank1_Channel, uint32_t Rank2_Channel, uint32_t Rank3_Channel, uint32_t Rank4_Channel);
```

## Parameters
- `ADCx`: ADC instance
- `TriggerSource`: This parameter can be one of the following values: LL_ADC_INJ_TRIG_SOFTWARE LL_ADC_INJ_TRIG_EXT_TIM1_TRGO LL_ADC_INJ_TRIG_EXT_TIM1_TRGO2 LL_ADC_INJ_TRIG_EXT_TIM1_CH4 LL_ADC_INJ_TRIG_EXT_TIM2_TRGO LL_ADC_INJ_TRIG_EXT_TIM2_CH1 LL_ADC_INJ_TRIG_EXT_TIM3_TRGO LL_ADC_INJ_TRIG_EXT_TIM3_CH1 LL_ADC_INJ_TRIG_EXT_TIM3_CH3 LL_ADC_INJ_TRIG_EXT_TIM3_CH4 LL_ADC_INJ_TRIG_EXT_TIM4_TRGO LL_ADC_INJ_TRIG_EXT_TIM6_TRGO LL_ADC_INJ_TRIG_EXT_TIM8_CH4 LL_ADC_INJ_TRIG_EXT_TIM8_TRGO LL_ADC_INJ_TRIG_EXT_TIM8_TRGO2 LL_ADC_INJ_TRIG_EXT_TIM15_TRGO LL_ADC_INJ_TRIG_EXT_EXTI_LINE15
- `ExternalTriggerEdge`: This parameter can be one of the following values: LL_ADC_INJ_TRIG_EXT_RISING LL_ADC_INJ_TRIG_EXT_FALLING LL_ADC_INJ_TRIG_EXT_RISINGFALLING Note: This parameter is discarded in case of SW start: parameter "TriggerSource" set to "LL_ADC_INJ_TRIG_SOFTWARE".
- `SequencerNbRanks`: This parameter can be one of the following values: LL_ADC_INJ_SEQ_SCAN_DISABLE LL_ADC_INJ_SEQ_SCAN_ENABLE_2RANKS LL_ADC_INJ_SEQ_SCAN_ENABLE_3RANKS LL_ADC_INJ_SEQ_SCAN_ENABLE_4RANKS
- `Rank1_Channel`: This parameter can be one of the following values: LL_ADC_CHANNEL_0 LL_ADC_CHANNEL_1 (7) LL_ADC_CHANNEL_2 (7) LL_ADC_CHANNEL_3 (7) LL_ADC_CHANNEL_4 (7) LL_ADC_CHANNEL_5 (7) LL_ADC_CHANNEL_6 LL_ADC_CHANNEL_7 LL_ADC_CHANNEL_8 LL_ADC_CHANNEL_9 LL_ADC_CHANNEL_10 LL_ADC_CHANNEL_11 LL_ADC_CHANNEL_12 LL_ADC_CHANNEL_13 LL_ADC_CHANNEL_14 LL_ADC_CHANNEL_15 LL_ADC_CHANNEL_16 LL_ADC_CHANNEL_17 LL_ADC_CHANNEL_18 LL_ADC_CHANNEL_VREFINT (1) LL_ADC_CHANNEL_TEMPSENSOR (4) LL_ADC_CHANNEL_VBAT (4) LL_ADC_CHANNEL_DAC1CH1 (5) LL_ADC_CHANNEL_DAC1CH2 (5) LL_ADC_CHANNEL_DAC1CH1_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH2_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH1_ADC3 (3)(6) LL_ADC_CHANNEL_DAC1CH2_ADC3 (3)(6) (1) On STM32L4, parameter available only on ADC instance: ADC1.\n (2) On STM32L4, parameter available only on ADC instance: ADC2.\n (3) On STM32L4, parameter available only on ADC instance: ADC3.\n (4) On STM32L4, parameter available only on ADC instances: ADC1, ADC3.\n (5) On STM32L4, parameter available on devices with only 1 ADC instance.\n (6) On STM32L4, parameter available on devices with several ADC instances.\n (7) On STM32L4, fast channel (0.188 us for 12-bit resolution (ADC conversion rate up to 5.33 Ms/s)). Other channels are slow channels (0.238 us for 12-bit resolution (ADC conversion rate up to 4.21 Ms/s)).
- `Rank2_Channel`: This parameter can be one of the following values: LL_ADC_CHANNEL_0 LL_ADC_CHANNEL_1 (7) LL_ADC_CHANNEL_2 (7) LL_ADC_CHANNEL_3 (7) LL_ADC_CHANNEL_4 (7) LL_ADC_CHANNEL_5 (7) LL_ADC_CHANNEL_6 LL_ADC_CHANNEL_7 LL_ADC_CHANNEL_8 LL_ADC_CHANNEL_9 LL_ADC_CHANNEL_10 LL_ADC_CHANNEL_11 LL_ADC_CHANNEL_12 LL_ADC_CHANNEL_13 LL_ADC_CHANNEL_14 LL_ADC_CHANNEL_15 LL_ADC_CHANNEL_16 LL_ADC_CHANNEL_17 LL_ADC_CHANNEL_18 LL_ADC_CHANNEL_VREFINT (1) LL_ADC_CHANNEL_TEMPSENSOR (4) LL_ADC_CHANNEL_VBAT (4) LL_ADC_CHANNEL_DAC1CH1 (5) LL_ADC_CHANNEL_DAC1CH2 (5) LL_ADC_CHANNEL_DAC1CH1_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH2_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH1_ADC3 (3)(6) LL_ADC_CHANNEL_DAC1CH2_ADC3 (3)(6) (1) On STM32L4, parameter available only on ADC instance: ADC1.\n (2) On STM32L4, parameter available only on ADC instance: ADC2.\n (3) On STM32L4, parameter available only on ADC instance: ADC3.\n (4) On STM32L4, parameter available only on ADC instances: ADC1, ADC3.\n (5) On STM32L4, parameter available on devices with only 1 ADC instance.\n (6) On STM32L4, parameter available on devices with several ADC instances.\n (7) On STM32L4, fast channel (0.188 us for 12-bit resolution (ADC conversion rate up to 5.33 Ms/s)). Other channels are slow channels (0.238 us for 12-bit resolution (ADC conversion rate up to 4.21 Ms/s)).
- `Rank3_Channel`: This parameter can be one of the following values: LL_ADC_CHANNEL_0 LL_ADC_CHANNEL_1 (7) LL_ADC_CHANNEL_2 (7) LL_ADC_CHANNEL_3 (7) LL_ADC_CHANNEL_4 (7) LL_ADC_CHANNEL_5 (7) LL_ADC_CHANNEL_6 LL_ADC_CHANNEL_7 LL_ADC_CHANNEL_8 LL_ADC_CHANNEL_9 LL_ADC_CHANNEL_10 LL_ADC_CHANNEL_11 LL_ADC_CHANNEL_12 LL_ADC_CHANNEL_13 LL_ADC_CHANNEL_14 LL_ADC_CHANNEL_15 LL_ADC_CHANNEL_16 LL_ADC_CHANNEL_17 LL_ADC_CHANNEL_18 LL_ADC_CHANNEL_VREFINT (1) LL_ADC_CHANNEL_TEMPSENSOR (4) LL_ADC_CHANNEL_VBAT (4) LL_ADC_CHANNEL_DAC1CH1 (5) LL_ADC_CHANNEL_DAC1CH2 (5) LL_ADC_CHANNEL_DAC1CH1_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH2_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH1_ADC3 (3)(6) LL_ADC_CHANNEL_DAC1CH2_ADC3 (3)(6) (1) On STM32L4, parameter available only on ADC instance: ADC1.\n (2) On STM32L4, parameter available only on ADC instance: ADC2.\n (3) On STM32L4, parameter available only on ADC instance: ADC3.\n (4) On STM32L4, parameter available only on ADC instances: ADC1, ADC3.\n (5) On STM32L4, parameter available on devices with only 1 ADC instance.\n (6) On STM32L4, parameter available on devices with several ADC instances.\n (7) On STM32L4, fast channel (0.188 us for 12-bit resolution (ADC conversion rate up to 5.33 Ms/s)). Other channels are slow channels (0.238 us for 12-bit resolution (ADC conversion rate up to 4.21 Ms/s)).
- `Rank4_Channel`: This parameter can be one of the following values: LL_ADC_CHANNEL_0 LL_ADC_CHANNEL_1 (7) LL_ADC_CHANNEL_2 (7) LL_ADC_CHANNEL_3 (7) LL_ADC_CHANNEL_4 (7) LL_ADC_CHANNEL_5 (7) LL_ADC_CHANNEL_6 LL_ADC_CHANNEL_7 LL_ADC_CHANNEL_8 LL_ADC_CHANNEL_9 LL_ADC_CHANNEL_10 LL_ADC_CHANNEL_11 LL_ADC_CHANNEL_12 LL_ADC_CHANNEL_13 LL_ADC_CHANNEL_14 LL_ADC_CHANNEL_15 LL_ADC_CHANNEL_16 LL_ADC_CHANNEL_17 LL_ADC_CHANNEL_18 LL_ADC_CHANNEL_VREFINT (1) LL_ADC_CHANNEL_TEMPSENSOR (4) LL_ADC_CHANNEL_VBAT (4) LL_ADC_CHANNEL_DAC1CH1 (5) LL_ADC_CHANNEL_DAC1CH2 (5) LL_ADC_CHANNEL_DAC1CH1_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH2_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH1_ADC3 (3)(6) LL_ADC_CHANNEL_DAC1CH2_ADC3 (3)(6) (1) On STM32L4, parameter available only on ADC instance: ADC1.\n (2) On STM32L4, parameter available only on ADC instance: ADC2.\n (3) On STM32L4, parameter available only on ADC instance: ADC3.\n (4) On STM32L4, parameter available only on ADC instances: ADC1, ADC3.\n (5) On STM32L4, parameter available on devices with only 1 ADC instance.\n (6) On STM32L4, parameter available on devices with several ADC instances.\n (7) On STM32L4, fast channel (0.188 us for 12-bit resolution (ADC conversion rate up to 5.33 Ms/s)). Other channels are slow channels (0.238 us for 12-bit resolution (ADC conversion rate up to 4.21 Ms/s)).

## Returns
None

## Notes from ST
- A context is a setting of group injected sequencer: - group injected trigger - sequencer length - sequencer ranks This function is intended to be used when contexts queue is enabled, because the sequence must be fully configured in one time (functions to set separately injected trigger and sequencer channels cannot be used): Refer to function @ref LL_ADC_INJ_SetQueueMode().
- In the contexts queue, only the active context can be read. The parameters of this function can be read using functions:
- On this STM32 series, to measure internal channels (VrefInt, TempSensor, ...), measurement paths to internal channels must be enabled separately. This can be done using function @ref LL_ADC_SetCommonPathInternalCh().
- On STM32L4, some fast channels are available: fast analog inputs coming from GPIO pads (ADC_IN1..5).
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must not be disabled. Can be enabled with or without conversion on going on either groups regular or injected.

## Registers it touches
- `JSQR` `JSQ4`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
