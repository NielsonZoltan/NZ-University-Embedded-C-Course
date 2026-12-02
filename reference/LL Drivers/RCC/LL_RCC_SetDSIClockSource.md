---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 9c88a4510b44
---
# LL_RCC_SetDSIClockSource

**Configure DSI clock source**

```c
void LL_RCC_SetDSIClockSource(uint32_t Source);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_DSI_CLKSOURCE_PHY LL_RCC_DSI_CLKSOURCE_PLL

## Returns
None

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `DSISEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
