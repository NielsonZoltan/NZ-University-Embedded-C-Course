---
tags: [reference, function, ll, module-adc]
status: stub
gen: 458d122d0cd4
---
# LL_ADC_SetMultiTwoSamplingDelay

**Set ADC multimode delay between 2 sampling phases.**

```c
void LL_ADC_SetMultiTwoSamplingDelay(ADC_Common_TypeDef *ADCxy_COMMON, uint32_t MultiTwoSamplingDelay);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )
- `MultiTwoSamplingDelay`: This parameter can be one of the following values: LL_ADC_MULTI_TWOSMP_DELAY_1CYCLE LL_ADC_MULTI_TWOSMP_DELAY_2CYCLES LL_ADC_MULTI_TWOSMP_DELAY_3CYCLES LL_ADC_MULTI_TWOSMP_DELAY_4CYCLES LL_ADC_MULTI_TWOSMP_DELAY_5CYCLES LL_ADC_MULTI_TWOSMP_DELAY_6CYCLES (1) LL_ADC_MULTI_TWOSMP_DELAY_7CYCLES (1) LL_ADC_MULTI_TWOSMP_DELAY_8CYCLES (2) LL_ADC_MULTI_TWOSMP_DELAY_9CYCLES (2) LL_ADC_MULTI_TWOSMP_DELAY_10CYCLES (2) LL_ADC_MULTI_TWOSMP_DELAY_11CYCLES (3) LL_ADC_MULTI_TWOSMP_DELAY_12CYCLES (3) (1) Parameter available only if ADC resolution is 12, 10 or 8 bits.\n (2) Parameter available only if ADC resolution is 12 or 10 bits.\n (3) Parameter available only if ADC resolution is 12 bits.

## Returns
None

## Notes from ST
- The sampling delay range depends on ADC resolution: - ADC resolution 12 bits can have maximum delay of 12 cycles. - ADC resolution 10 bits can have maximum delay of 10 cycles. - ADC resolution 8 bits can have maximum delay of 8 cycles. - ADC resolution 6 bits can have maximum delay of 6 cycles.
- On this STM32 series, setting of this feature is conditioned to ADC state: All ADC instances of the ADC common group must be disabled. This check can be done with function @ref LL_ADC_IsEnabled() for each ADC instance or by using helper macro helper macro

## Registers it touches
- `CCR` `DELAY`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
