---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 47451b9447d3
---
# LL_RCC_PLL_Disable

**Disable PLL**

```c
void LL_RCC_PLL_Disable(void);
```

## Returns
None

## Notes from ST
- Cannot be disabled if the PLL clock is used as the system clock

## Registers it touches
- [[RCC_CR.PLLON]] (`CR` `PLLON`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
