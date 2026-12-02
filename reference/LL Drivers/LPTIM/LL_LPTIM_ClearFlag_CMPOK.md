---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 5ec10640315b
---
# LL_LPTIM_ClearFlag_CMPOK

**Clear the compare register update interrupt flag (CMPOKCF).**

```c
void LL_LPTIM_ClearFlag_CMPOK(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_ICR.CMPOKCF]] (`ICR` `CMPOKCF`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
