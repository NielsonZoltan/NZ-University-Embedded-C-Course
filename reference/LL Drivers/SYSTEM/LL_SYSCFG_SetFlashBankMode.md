---
tags: [reference, function, ll, module-system]
status: stub
gen: 298c397f26a1
---
# LL_SYSCFG_SetFlashBankMode

**Select Flash bank mode (Bank flashed at 0x08000000)**

```c
void LL_SYSCFG_SetFlashBankMode(uint32_t Bank);
```

## Parameters
- `Bank`: This parameter can be one of the following values: LL_SYSCFG_BANKMODE_BANK1 LL_SYSCFG_BANKMODE_BANK2

## Returns
None

## Registers it touches
- `SYSCFG_MEMRMP` `FB_MODE`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
