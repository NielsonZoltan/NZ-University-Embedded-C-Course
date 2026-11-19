---
tags: [reference, function, ll, module-adc]
status: stub
gen: da2eca8f55e1
---
# LL_ADC_SetMultimode

**Set ADC multimode configuration to operate in independent mode or multimode (for devices with several ADC instances).**

```c
void LL_ADC_SetMultimode(ADC_Common_TypeDef *ADCxy_COMMON, uint32_t Multimode);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )
- `Multimode`: This parameter can be one of the following values: LL_ADC_MULTI_INDEPENDENT LL_ADC_MULTI_DUAL_REG_SIMULT LL_ADC_MULTI_DUAL_REG_INTERL LL_ADC_MULTI_DUAL_INJ_SIMULT LL_ADC_MULTI_DUAL_INJ_ALTERN LL_ADC_MULTI_DUAL_REG_SIM_INJ_SIM LL_ADC_MULTI_DUAL_REG_SIM_INJ_ALT LL_ADC_MULTI_DUAL_REG_INT_INJ_SIM

## Returns
None

## Notes from ST
- If multimode configuration: the selected ADC instance is either master or slave depending on hardware. Refer to reference manual.
- On this STM32 series, setting of this feature is conditioned to ADC state: All ADC instances of the ADC common group must be disabled. This check can be done with function @ref LL_ADC_IsEnabled() for each ADC instance or by using helper macro

## Registers it touches
- `CCR` `DUAL`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
