---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 2e91f33aa6db
---
# LL_RCC_OCTOSPI2_DelayConfig

**Configure OCTOSPI2 DQS delay**

```c
void LL_RCC_OCTOSPI2_DelayConfig(uint32_t Delay);
```

## Parameters
- `Delay`: OCTOSPI2 DQS delay between 0 and 15

## Returns
None

## Registers it touches
- `DLYCFGR` `OCTOSPI2_DLY`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
