---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f14477c47736
---
# LL_RCC_LSCO_SetSource

**Configure Low speed clock selection**

```c
void LL_RCC_LSCO_SetSource(uint32_t Source);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_LSCO_CLKSOURCE_LSI LL_RCC_LSCO_CLKSOURCE_LSE

## Returns
None

## Registers it touches
- [[RCC_BDCR.LSCOSEL]] (`BDCR` `LSCOSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
