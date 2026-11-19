---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c6f48582a6f2
---
# LL_RCC_LSE_DisableCSS

**Disable Clock security system on LSE.**

```c
void LL_RCC_LSE_DisableCSS(void);
```

## Returns
None

## Notes from ST
- Clock security system can be disabled only after a LSE failure detection. In that case it MUST be disabled by software.

## Registers it touches
- [[RCC_BDCR.LSECSSON]] (`BDCR` `LSECSSON`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
