---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f7b7e2bacba2
---
# LL_RCC_MSI_IsEnabledRangeSelect

**Check if MSI clock range is selected with MSIRANGE register**

```c
uint32_t LL_RCC_MSI_IsEnabledRangeSelect(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CR.MSIRGSEL]] (`CR` `MSIRGSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
