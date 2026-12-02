---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 2e5c5044479c
---
# LL_RCC_IsActiveFlag_WWDGRST

**Check if RCC flag Window Watchdog reset is set or not.**

```c
uint32_t LL_RCC_IsActiveFlag_WWDGRST(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_CSR.WWDGRSTF]] (`CSR` `WWDGRSTF`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
