---
tags: [reference, function, ll, module-adc]
status: stub
gen: 67b342fe5044
---
# LL_ADC_DeInit

**De-initialize registers of the selected ADC instance to their default reset values.**

```c
ErrorStatus LL_ADC_DeInit(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: ADC registers are de-initialized - ERROR: ADC registers are not de-initialized

## Notes from ST
- To reset all ADC instances quickly (perform a hard reset), use function @ref LL_ADC_CommonDeInit().
- If this functions returns error status, it means that ADC instance is in an unknown state. In this case, perform a hard reset using high level clock source RCC ADC reset. Caution: On this STM32 series, if several ADC instances are available on the selected device, RCC ADC reset will reset all ADC instances belonging to the common ADC instance. Refer to function @ref LL_ADC_CommonDeInit().

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.c`
