---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 380df981657c
---
# LL_RCC_PLLSAI2_GetDIVR

**Get PLLSAI2 division factor for PLLSAI2DIVR**

```c
uint32_t LL_RCC_PLLSAI2_GetDIVR(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used for LTDC domain clock

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `PLLSAI2DIVR`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
