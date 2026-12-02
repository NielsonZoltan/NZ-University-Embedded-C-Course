---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f58647ec77f9
---
# LL_RCC_SetClkAfterWakeFromStop

**Set Clock After Wake-Up From Stop mode**

```c
void LL_RCC_SetClkAfterWakeFromStop(uint32_t Clock);
```

## Parameters
- `Clock`: This parameter can be one of the following values: LL_RCC_STOP_WAKEUPCLOCK_MSI LL_RCC_STOP_WAKEUPCLOCK_HSI

## Returns
None

## Registers it touches
- [[RCC_CFGR.STOPWUCK]] (`CFGR` `STOPWUCK`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
