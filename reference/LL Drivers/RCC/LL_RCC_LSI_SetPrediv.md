---
tags: [reference, function, ll, module-rcc]
status: stub
gen: d187c64b55a9
---
# LL_RCC_LSI_SetPrediv

**Set LSI division factor**

```c
void LL_RCC_LSI_SetPrediv(uint32_t LSI_PREDIV);
```

## Parameters
- `LSI_PREDIV`: This parameter can be one of the following values: LL_RCC_LSI_PREDIV_1 LL_RCC_LSI_PREDIV_128

## Returns
None

## Registers it touches
- [[RCC_CSR]] (`CSR` `LSIPREDIV`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
