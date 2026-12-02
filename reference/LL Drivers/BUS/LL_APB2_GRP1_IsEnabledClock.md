---
tags: [reference, function, ll, module-bus]
status: stub
gen: 6f135c879d91
---
# LL_APB2_GRP1_IsEnabledClock

**Check if APB2 peripheral clock is enabled or not**

```c
uint32_t LL_APB2_GRP1_IsEnabledClock(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_APB2_GRP1_PERIPH_SYSCFG LL_APB2_GRP1_PERIPH_FW LL_APB2_GRP1_PERIPH_SDMMC1 (*) LL_APB2_GRP1_PERIPH_TIM1 LL_APB2_GRP1_PERIPH_SPI1 LL_APB2_GRP1_PERIPH_TIM8 (*) LL_APB2_GRP1_PERIPH_USART1 LL_APB2_GRP1_PERIPH_TIM15 LL_APB2_GRP1_PERIPH_TIM16 LL_APB2_GRP1_PERIPH_TIM17 (*) LL_APB2_GRP1_PERIPH_SAI1 LL_APB2_GRP1_PERIPH_SAI2 (*) LL_APB2_GRP1_PERIPH_DFSDM1 (*) LL_APB2_GRP1_PERIPH_LTDC (*) LL_APB2_GRP1_PERIPH_DSI (*) (*) value not defined in all devices.

## Returns
State of Periphs (1 or 0).

## Registers it touches
- [[RCC_APB2ENR]] (`APB2ENR` `DSIEN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
