---
tags: [reference, function, ll, module-bus]
status: stub
gen: f5badc605312
---
# LL_APB2_GRP1_ReleaseReset

**Release APB2 peripherals reset.**

```c
void LL_APB2_GRP1_ReleaseReset(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_APB2_GRP1_PERIPH_ALL LL_APB2_GRP1_PERIPH_SYSCFG LL_APB2_GRP1_PERIPH_SDMMC1 (*) LL_APB2_GRP1_PERIPH_TIM1 LL_APB2_GRP1_PERIPH_SPI1 LL_APB2_GRP1_PERIPH_TIM8 (*) LL_APB2_GRP1_PERIPH_USART1 LL_APB2_GRP1_PERIPH_TIM15 LL_APB2_GRP1_PERIPH_TIM16 LL_APB2_GRP1_PERIPH_TIM17 (*) LL_APB2_GRP1_PERIPH_SAI1 LL_APB2_GRP1_PERIPH_SAI2 (*) LL_APB2_GRP1_PERIPH_DFSDM1 (*) LL_APB2_GRP1_PERIPH_LTDC (*) LL_APB2_GRP1_PERIPH_DSI (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_APB2RSTR]] (`APB2RSTR` `DSIRST`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
