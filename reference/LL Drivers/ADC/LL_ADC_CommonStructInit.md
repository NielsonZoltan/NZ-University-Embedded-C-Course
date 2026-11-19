---
tags: [reference, function, ll, module-adc]
status: stub
gen: d8496726ebc7
---
# LL_ADC_CommonStructInit

**Set each @ref LL_ADC_CommonInitTypeDef field to default value.**

```c
void LL_ADC_CommonStructInit(LL_ADC_CommonInitTypeDef *pADC_CommonInitStruct);
```

## Parameters
- `pADC_CommonInitStruct`: Pointer to a @ref LL_ADC_CommonInitTypeDef structure whose fields will be set to default values.

## Returns
None

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.c`
