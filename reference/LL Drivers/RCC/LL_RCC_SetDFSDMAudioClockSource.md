---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f782d999abcf
---
# LL_RCC_SetDFSDMAudioClockSource

**Configure DFSDM Audio clock source**

```c
void LL_RCC_SetDFSDMAudioClockSource(uint32_t Source);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_DFSDM1_AUDIO_CLKSOURCE_SAI1 LL_RCC_DFSDM1_AUDIO_CLKSOURCE_HSI LL_RCC_DFSDM1_AUDIO_CLKSOURCE_MSI

## Returns
None

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `ADFSDM1SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
