---
tags: [reference, function, ll, module-adc]
status: stub
gen: fe64fa763555
---
# LL_ADC_GetMultimode

**Get ADC multimode configuration to operate in independent mode or multimode (for devices with several ADC instances).**

```c
uint32_t LL_ADC_GetMultimode(const ADC_Common_TypeDef *ADCxy_COMMON);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )

## Returns
Returned value can be one of the following values:

## Notes from ST
- If multimode configuration: the selected ADC instance is either master or slave depending on hardware. Refer to reference manual.

## Registers it touches
- `CCR` `DUAL`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
