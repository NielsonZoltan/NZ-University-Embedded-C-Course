---
tags: [reference, function, ll, module-adc]
status: stub
gen: b40d7278f772
---
# LL_ADC_IsActiveFlag_SLV_OVR

**Get flag multimode ADC group regular overrun of the ADC slave.**

```c
uint32_t LL_ADC_IsActiveFlag_SLV_OVR(const ADC_Common_TypeDef *ADCxy_COMMON);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )

## Returns
State of bit (1 or 0).

## Registers it touches
- `CSR` `OVR_SLV`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
