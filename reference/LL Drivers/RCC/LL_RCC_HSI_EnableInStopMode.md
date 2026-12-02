---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 60df5a458c1d
---
# LL_RCC_HSI_EnableInStopMode

**Enable HSI even in stop mode**

```c
void LL_RCC_HSI_EnableInStopMode(void);
```

## Returns
None

## Notes from ST
- HSI oscillator is forced ON even in Stop mode

## Registers it touches
- [[RCC_CR.HSIKERON]] (`CR` `HSIKERON`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
