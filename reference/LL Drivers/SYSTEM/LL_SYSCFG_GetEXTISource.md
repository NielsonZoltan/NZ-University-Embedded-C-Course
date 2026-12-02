---
tags: [reference, function, ll, module-system]
status: stub
gen: f52a485a8368
---
# LL_SYSCFG_GetEXTISource

**Get the configured defined for specific EXTI Line**

```c
uint32_t LL_SYSCFG_GetEXTISource(uint32_t Line);
```

## Parameters
- `Line`: This parameter can be one of the following values: LL_SYSCFG_EXTI_LINE0 LL_SYSCFG_EXTI_LINE1 LL_SYSCFG_EXTI_LINE2 LL_SYSCFG_EXTI_LINE3 LL_SYSCFG_EXTI_LINE4 LL_SYSCFG_EXTI_LINE5 LL_SYSCFG_EXTI_LINE6 LL_SYSCFG_EXTI_LINE7 LL_SYSCFG_EXTI_LINE8 LL_SYSCFG_EXTI_LINE9 LL_SYSCFG_EXTI_LINE10 LL_SYSCFG_EXTI_LINE11 LL_SYSCFG_EXTI_LINE12 LL_SYSCFG_EXTI_LINE13 LL_SYSCFG_EXTI_LINE14 LL_SYSCFG_EXTI_LINE15

## Returns
Returned value can be one of the following values: (*) value not defined in all devices

## Registers it touches
- `SYSCFG_EXTICR4` `EXTIx`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
