---
tags: [reference, function, ll, module-rcc]
status: stub
gen: a7f5ea01dea5
---
# LL_RCC_MSI_EnableRangeSelection

**Enable MSI clock range selection with MSIRANGE register**

```c
void LL_RCC_MSI_EnableRangeSelection(void);
```

## Returns
None

## Notes from ST
- Write 0 has no effect. After a standby or a reset MSIRGSEL is at 0 and the MSI range value is provided by MSISRANGE

## Registers it touches
- [[RCC_CR.MSIRGSEL]] (`CR` `MSIRGSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
