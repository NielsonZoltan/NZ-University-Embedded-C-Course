---
tags: [reference, function, ll, module-system]
status: stub
gen: 8aca8ba00021
---
# LL_DBGMCU_DisableDBGStandbyMode

**Disable the Debug Module during STANDBY mode**

```c
void LL_DBGMCU_DisableDBGStandbyMode(void);
```

## Returns
None

## Registers it touches
- `DBGMCU_CR` `DBG_STANDBY`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
