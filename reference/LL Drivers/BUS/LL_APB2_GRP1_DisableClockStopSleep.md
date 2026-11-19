---
tags: [reference, function, ll, module-bus]
status: stub
gen: 9c2f30e640fe
---
# LL_APB2_GRP1_DisableClockStopSleep

**Disable APB2 peripheral clocks in Sleep and Stop modes**

```c
void LL_APB2_GRP1_DisableClockStopSleep(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_APB2_GRP1_PERIPH_SYSCFG LL_APB2_GRP1_PERIPH_SDMMC1 (*) LL_APB2_GRP1_PERIPH_TIM1 LL_APB2_GRP1_PERIPH_SPI1 LL_APB2_GRP1_PERIPH_TIM8 (*) LL_APB2_GRP1_PERIPH_USART1 LL_APB2_GRP1_PERIPH_TIM15 LL_APB2_GRP1_PERIPH_TIM16 LL_APB2_GRP1_PERIPH_TIM17 (*) LL_APB2_GRP1_PERIPH_SAI1 LL_APB2_GRP1_PERIPH_SAI2 (*) LL_APB2_GRP1_PERIPH_DFSDM1 (*) LL_APB2_GRP1_PERIPH_LTDC (*) LL_APB2_GRP1_PERIPH_DSI (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_APB2SMENR]] (`APB2SMENR` `DSISMEN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
