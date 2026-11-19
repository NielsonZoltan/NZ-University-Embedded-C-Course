---
tags: [reference, function, ll, module-system]
status: stub
gen: bfae7b446790
---
# LL_SYSCFG_GetFlashBankMode

**Get Flash bank mode (Bank flashed at 0x08000000)**

```c
uint32_t LL_SYSCFG_GetFlashBankMode(void);
```

## Returns
Returned value can be one of the following values:

## Registers it touches
- `SYSCFG_MEMRMP` `FB_MODE`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
