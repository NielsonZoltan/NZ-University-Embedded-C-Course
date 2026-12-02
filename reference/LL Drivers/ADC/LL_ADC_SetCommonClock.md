---
tags: [reference, function, ll, module-adc]
status: stub
gen: 6c8e54b97739
---
# LL_ADC_SetCommonClock

**Set parameter common to several ADC: Clock source and prescaler.**

```c
void LL_ADC_SetCommonClock(ADC_Common_TypeDef *ADCxy_COMMON, uint32_t CommonClock);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )
- `CommonClock`: This parameter can be one of the following values: LL_ADC_CLOCK_SYNC_PCLK_DIV1 LL_ADC_CLOCK_SYNC_PCLK_DIV2 LL_ADC_CLOCK_SYNC_PCLK_DIV4 LL_ADC_CLOCK_ASYNC_DIV1 LL_ADC_CLOCK_ASYNC_DIV2 LL_ADC_CLOCK_ASYNC_DIV4 LL_ADC_CLOCK_ASYNC_DIV6 LL_ADC_CLOCK_ASYNC_DIV8 LL_ADC_CLOCK_ASYNC_DIV10 LL_ADC_CLOCK_ASYNC_DIV12 LL_ADC_CLOCK_ASYNC_DIV16 LL_ADC_CLOCK_ASYNC_DIV32 LL_ADC_CLOCK_ASYNC_DIV64 LL_ADC_CLOCK_ASYNC_DIV128 LL_ADC_CLOCK_ASYNC_DIV256

## Returns
None

## Notes from ST
- On this STM32 series, if ADC group injected is used, some clock ratio constraints between ADC clock and AHB clock must be respected. Refer to reference manual.
- On this STM32 series, setting of this feature is conditioned to ADC state: All ADC instances of the ADC common group must be disabled. This check can be done with function @ref LL_ADC_IsEnabled() for each ADC instance or by using helper macro helper macro

## Registers it touches
- `CCR` `PRESC`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
