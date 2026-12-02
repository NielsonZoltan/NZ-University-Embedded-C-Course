---
tags: [reference, function, ll, module-adc]
status: stub
gen: 351a8f31a9f6
---
# LL_ADC_SetChannelSamplingTime

**Set sampling time of the selected ADC channel Unit: ADC clock cycles.**

```c
void LL_ADC_SetChannelSamplingTime(ADC_TypeDef *ADCx, uint32_t Channel, uint32_t SamplingTime);
```

## Parameters
- `ADCx`: ADC instance
- `Channel`: This parameter can be one of the following values: LL_ADC_CHANNEL_0 LL_ADC_CHANNEL_1 (7) LL_ADC_CHANNEL_2 (7) LL_ADC_CHANNEL_3 (7) LL_ADC_CHANNEL_4 (7) LL_ADC_CHANNEL_5 (7) LL_ADC_CHANNEL_6 LL_ADC_CHANNEL_7 LL_ADC_CHANNEL_8 LL_ADC_CHANNEL_9 LL_ADC_CHANNEL_10 LL_ADC_CHANNEL_11 LL_ADC_CHANNEL_12 LL_ADC_CHANNEL_13 LL_ADC_CHANNEL_14 LL_ADC_CHANNEL_15 LL_ADC_CHANNEL_16 LL_ADC_CHANNEL_17 LL_ADC_CHANNEL_18 LL_ADC_CHANNEL_VREFINT (1) LL_ADC_CHANNEL_TEMPSENSOR (4) LL_ADC_CHANNEL_VBAT (4) LL_ADC_CHANNEL_DAC1CH1 (5) LL_ADC_CHANNEL_DAC1CH2 (5) LL_ADC_CHANNEL_DAC1CH1_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH2_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH1_ADC3 (3)(6) LL_ADC_CHANNEL_DAC1CH2_ADC3 (3)(6) (1) On STM32L4, parameter available only on ADC instance: ADC1.\n (2) On STM32L4, parameter available only on ADC instance: ADC2.\n (3) On STM32L4, parameter available only on ADC instance: ADC3.\n (4) On STM32L4, parameter available only on ADC instances: ADC1, ADC3.\n (5) On STM32L4, parameter available on devices with only 1 ADC instance.\n (6) On STM32L4, parameter available on devices with several ADC instances.\n (7) On STM32L4, fast channel (0.188 us for 12-bit resolution (ADC conversion rate up to 5.33 Ms/s)). Other channels are slow channels (0.238 us for 12-bit resolution (ADC conversion rate up to 4.21 Ms/s)).
- `SamplingTime`: This parameter can be one of the following values: LL_ADC_SAMPLINGTIME_2CYCLES_5 (1) LL_ADC_SAMPLINGTIME_6CYCLES_5 LL_ADC_SAMPLINGTIME_12CYCLES_5 LL_ADC_SAMPLINGTIME_24CYCLES_5 LL_ADC_SAMPLINGTIME_47CYCLES_5 LL_ADC_SAMPLINGTIME_92CYCLES_5 LL_ADC_SAMPLINGTIME_247CYCLES_5 LL_ADC_SAMPLINGTIME_640CYCLES_5 (1) On some devices, ADC sampling time 2.5 ADC clock cycles can be replaced by 3.5 ADC clock cycles. Refer to function @ref LL_ADC_SetSamplingTimeCommonConfig().

## Returns
None

## Notes from ST
- On this device, sampling time is on channel scope: independently of channel mapped on ADC group regular or injected.
- In case of internal channel (VrefInt, TempSensor, ...) to be converted: sampling time constraints must be respected (sampling time can be adjusted in function of ADC clock frequency and sampling time setting). Refer to device datasheet for timings values (parameters TS_vrefint, TS_temp, ...).
- Conversion time is the addition of sampling time and processing time. On this STM32 series, ADC processing time is: - 12.5 ADC clock cycles at ADC resolution 12 bits - 10.5 ADC clock cycles at ADC resolution 10 bits - 8.5 ADC clock cycles at ADC resolution 8 bits - 6.5 ADC clock cycles at ADC resolution 6 bits
- In case of ADC conversion of internal channel (VrefInt, temperature sensor, ...), a sampling time minimum value is required. Refer to device datasheet.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `SMPR2` `SMP18`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
