---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 7f69be07677d
---
# LL_RCC_PLLSAI1_DisableDomain_SAI

**Disable PLLSAI1 output mapped on SAI domain clock**

```c
void LL_RCC_PLLSAI1_DisableDomain_SAI(void);
```

## Returns
None

## Notes from ST
- In order to save power, when of the PLLSAI1 is not used, should be 0

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1PEN`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
