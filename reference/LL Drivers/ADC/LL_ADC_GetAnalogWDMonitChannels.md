---
tags: [reference, function, ll, module-adc]
status: stub
gen: 5dce4ec151d8
---
# LL_ADC_GetAnalogWDMonitChannels

**Get ADC analog watchdog monitored channel.**

```c
uint32_t LL_ADC_GetAnalogWDMonitChannels(const ADC_TypeDef *ADCx, uint32_t AWDy);
```

## Parameters
- `ADCx`: ADC instance
- `AWDy`: This parameter can be one of the following values: LL_ADC_AWD1 LL_ADC_AWD2 (1) LL_ADC_AWD3 (1) (1) On this AWD number, monitored channel can be retrieved if only 1 channel is programmed (or none or all channels). This function cannot retrieve monitored channel if multiple channels are programmed simultaneously by bitfield.

## Returns
Returned value can be one of the following values: (0) On STM32L4, parameter available only on analog watchdog number: AWD1.

## Notes from ST
- Usage of the returned channel number: - To reinject this channel into another function LL_ADC_xxx: the returned channel number is only partly formatted on definition of literals LL_ADC_CHANNEL_x. Therefore, it has to be compared with parts of literals LL_ADC_CHANNEL_x or using helper macro @ref __LL_ADC_CHANNEL_TO_DECIMAL_NB(). Then the selected literal LL_ADC_CHANNEL_x can be used as parameter for another function. - To get the channel number in decimal format: process the returned value with the helper macro
- On this STM32 series, there are 2 kinds of analog watchdog instance: - AWD standard (instance AWD1): - channels monitored: can monitor 1 channel or all channels. - groups monitored: ADC groups regular and-or injected. - resolution: resolution is not limited (corresponds to ADC resolution configured). - AWD flexible (instances AWD2, AWD3): - channels monitored: flexible on channels monitored, selection is channel wise, from from 1 to all channels. Specificity of this analog watchdog: Multiple channels can be selected. For example: (LL_ADC_AWD_CHANNEL4_REG_INJ | LL_ADC_AWD_CHANNEL5_REG_INJ | ...) - groups monitored: not selection possible (monitoring on both groups regular and injected). Channels selected are monitored on groups regular and injected: LL_ADC_AWD_CHANNELxx_REG_INJ (do not use parameters LL_ADC_AWD_CHANNELxx_REG and LL_ADC_AWD_CHANNELxx_INJ) - resolution: resolution is limited to 8 bits: if ADC resolution is 12 bits the 4 LSB are ignored, if ADC resolution is 10 bits the 2 LSB are ignored.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `AWD3CR` `AWD3CH`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
