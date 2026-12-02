---
tags: [reference, function, ll, module-adc]
status: stub
gen: 65d551cb0ba4
---
# LL_ADC_INJ_GetSequencerRanks

**Get ADC group injected sequence: channel on the selected sequence rank.**

```c
uint32_t LL_ADC_INJ_GetSequencerRanks(const ADC_TypeDef *ADCx, uint32_t Rank);
```

## Parameters
- `ADCx`: ADC instance
- `Rank`: This parameter can be one of the following values: LL_ADC_INJ_RANK_1 LL_ADC_INJ_RANK_2 LL_ADC_INJ_RANK_3 LL_ADC_INJ_RANK_4

## Returns
Returned value can be one of the following values: (1) On STM32L4, parameter available only on ADC instance: ADC1.\n (2) On STM32L4, parameter available only on ADC instance: ADC2.\n (3) On STM32L4, parameter available only on ADC instance: ADC3.\n (4) On STM32L4, parameter available only on ADC instances: ADC1, ADC3.\n (5) On STM32L4, parameter available on devices with only 1 ADC instance.\n (6) On STM32L4, parameter available on devices with several ADC instances.\n (7) On STM32L4, fast channel (0.188 us for 12-bit resolution (ADC conversion rate up to 5.33 Ms/s)). Other channels are slow channels (0.238 us for 12-bit resolution (ADC conversion rate up to 4.21 Ms/s)).\n (1, 2, 3, 4) For ADC channel read back from ADC register, comparison with internal channel parameter to be done using helper macro @ref __LL_ADC_CHANNEL_INTERNAL_TO_EXTERNAL().

## Notes from ST
- Depending on devices and packages, some channels may not be available. Refer to device datasheet for channels availability.
- Usage of the returned channel number: - To reinject this channel into another function LL_ADC_xxx: the returned channel number is only partly formatted on definition of literals LL_ADC_CHANNEL_x. Therefore, it has to be compared with parts of literals LL_ADC_CHANNEL_x or using helper macro @ref __LL_ADC_CHANNEL_TO_DECIMAL_NB(). Then the selected literal LL_ADC_CHANNEL_x can be used as parameter for another function. - To get the channel number in decimal format: process the returned value with the helper macro

## Registers it touches
- `JSQR` `JSQ4`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
