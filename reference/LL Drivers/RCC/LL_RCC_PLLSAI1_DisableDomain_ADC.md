---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 608471c80dbe
---
# LL_RCC_PLLSAI1_DisableDomain_ADC

**Disable PLLSAI1 output mapped on ADC domain clock**

```c
void LL_RCC_PLLSAI1_DisableDomain_ADC(void);
```

## Returns
None

## Notes from ST
- In order to save power, when of the PLLSAI1 is not used, Main PLLSAI1 should be 0

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1REN`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
