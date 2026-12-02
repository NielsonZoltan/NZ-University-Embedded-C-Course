---
tags: [reference, function, ll, module-adc]
status: stub
gen: 9cc780da2c68
---
# LL_ADC_SetOffsetState

**Set for the ADC selected offset instance 1, 2, 3 or 4: force offset state disable or enable without modifying offset channel or offset value.**

```c
void LL_ADC_SetOffsetState(ADC_TypeDef *ADCx, uint32_t Offsety, uint32_t OffsetState);
```

## Parameters
- `ADCx`: ADC instance
- `Offsety`: This parameter can be one of the following values: LL_ADC_OFFSET_1 LL_ADC_OFFSET_2 LL_ADC_OFFSET_3 LL_ADC_OFFSET_4
- `OffsetState`: This parameter can be one of the following values: LL_ADC_OFFSET_DISABLE LL_ADC_OFFSET_ENABLE

## Returns
None

## Notes from ST
- This function should be needed only in case of offset to be enabled-disabled dynamically, and should not be needed in other cases: function LL_ADC_SetOffset() automatically enables the offset.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `OFR4` `OFFSET4_EN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
