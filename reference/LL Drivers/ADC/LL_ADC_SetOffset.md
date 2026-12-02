---
tags: [reference, function, ll, module-adc]
status: stub
gen: 15d778da0d4d
---
# LL_ADC_SetOffset

**Set ADC selected offset instance 1, 2, 3 or 4.**

```c
void LL_ADC_SetOffset(ADC_TypeDef *ADCx, uint32_t Offsety, uint32_t Channel, uint32_t OffsetLevel);
```

## Parameters
- `ADCx`: ADC instance
- `Offsety`: This parameter can be one of the following values: LL_ADC_OFFSET_1 LL_ADC_OFFSET_2 LL_ADC_OFFSET_3 LL_ADC_OFFSET_4
- `Channel`: This parameter can be one of the following values: LL_ADC_CHANNEL_0 LL_ADC_CHANNEL_1 (7) LL_ADC_CHANNEL_2 (7) LL_ADC_CHANNEL_3 (7) LL_ADC_CHANNEL_4 (7) LL_ADC_CHANNEL_5 (7) LL_ADC_CHANNEL_6 LL_ADC_CHANNEL_7 LL_ADC_CHANNEL_8 LL_ADC_CHANNEL_9 LL_ADC_CHANNEL_10 LL_ADC_CHANNEL_11 LL_ADC_CHANNEL_12 LL_ADC_CHANNEL_13 LL_ADC_CHANNEL_14 LL_ADC_CHANNEL_15 LL_ADC_CHANNEL_16 LL_ADC_CHANNEL_17 LL_ADC_CHANNEL_18 LL_ADC_CHANNEL_VREFINT (1) LL_ADC_CHANNEL_TEMPSENSOR (4) LL_ADC_CHANNEL_VBAT (4) LL_ADC_CHANNEL_DAC1CH1 (5) LL_ADC_CHANNEL_DAC1CH2 (5) LL_ADC_CHANNEL_DAC1CH1_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH2_ADC2 (2)(6) LL_ADC_CHANNEL_DAC1CH1_ADC3 (3)(6) LL_ADC_CHANNEL_DAC1CH2_ADC3 (3)(6) (1) On STM32L4, parameter available only on ADC instance: ADC1.\n (2) On STM32L4, parameter available only on ADC instance: ADC2.\n (3) On STM32L4, parameter available only on ADC instance: ADC3.\n (4) On STM32L4, parameter available only on ADC instances: ADC1, ADC3.\n (5) On STM32L4, parameter available on devices with only 1 ADC instance.\n (6) On STM32L4, parameter available on devices with several ADC instances.\n (7) On STM32L4, fast channel (0.188 us for 12-bit resolution (ADC conversion rate up to 5.33 Ms/s)). Other channels are slow channels (0.238 us for 12-bit resolution (ADC conversion rate up to 4.21 Ms/s)).
- `OffsetLevel`: Value between Min_Data=0x000 and Max_Data=0xFFF

## Returns
None

## Notes from ST
- This function set the 2 items of offset configuration: - ADC channel to which the offset programmed will be applied (independently of channel mapped on ADC group regular or group injected) - Offset level (offset to be subtracted from the raw converted data).
- Caution: Offset format is dependent to ADC resolution: offset has to be left-aligned on bit 11, the LSB (right bits) are set to 0.
- This function enables the offset, by default. It can be forced to disable state using function LL_ADC_SetOffsetState().
- If a channel is mapped on several offsets numbers, only the offset with the lowest value is considered for the subtraction.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.
- On STM32L4, some fast channels are available: fast analog inputs coming from GPIO pads (ADC_IN1..5).

## Registers it touches
- `OFR4` `OFFSET4_EN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
