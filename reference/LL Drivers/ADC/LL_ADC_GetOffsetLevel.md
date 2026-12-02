---
tags: [reference, function, ll, module-adc]
status: stub
gen: 7768c2f23da2
---
# LL_ADC_GetOffsetLevel

**Get for the ADC selected offset instance 1, 2, 3 or 4: Offset level (offset to be subtracted from the raw converted data).**

```c
uint32_t LL_ADC_GetOffsetLevel(const ADC_TypeDef *ADCx, uint32_t Offsety);
```

## Parameters
- `ADCx`: ADC instance
- `Offsety`: This parameter can be one of the following values: LL_ADC_OFFSET_1 LL_ADC_OFFSET_2 LL_ADC_OFFSET_3 LL_ADC_OFFSET_4

## Returns
Value between Min_Data=0x000 and Max_Data=0xFFF

## Notes from ST
- Caution: Offset format is dependent to ADC resolution: offset has to be left-aligned on bit 11, the LSB (right bits) are set to 0.

## Registers it touches
- `OFR4` `OFFSET4`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
