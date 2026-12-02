---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c644d7f86310
---
# LL_RCC_PLLSAI2_DisableDomain_LTDC

**Disable PLLSAI2 output mapped on LTDC domain clock**

```c
void LL_RCC_PLLSAI2_DisableDomain_LTDC(void);
```

## Returns
None

## Notes from ST
- In order to save power, when of the PLLSAI2 is not used, Main PLLSAI2 should be 0

## Registers it touches
- `PLLSAI2CFGR` `PLLSAI2REN`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
