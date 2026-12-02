---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 72c431a9351e
---
# LL_RCC_OCTOSPI1_DelayConfig

**Configure OCTOSPI1 DQS delay**

```c
void LL_RCC_OCTOSPI1_DelayConfig(uint32_t Delay);
```

## Parameters
- `Delay`: OCTOSPI1 DQS delay between 0 and 15

## Returns
None

## Registers it touches
- `DLYCFGR` `OCTOSPI1_DLY`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
