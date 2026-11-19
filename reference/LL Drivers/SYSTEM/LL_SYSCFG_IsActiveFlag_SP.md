---
tags: [reference, function, ll, module-system]
status: stub
gen: 38d427755a26
---
# LL_SYSCFG_IsActiveFlag_SP

**Check if SRAM2 parity error detected**

```c
uint32_t LL_SYSCFG_IsActiveFlag_SP(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `SYSCFG_CFGR2` `SPF`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
