---
tags: [reference, function, ll, module-bus]
status: stub
gen: b2303a7fb40b
---
# LL_APB1_GRP1_IsEnabledClock

**Check if APB1 peripheral clock is enabled or not**

```c
uint32_t LL_APB1_GRP1_IsEnabledClock(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_APB1_GRP1_PERIPH_TIM2 LL_APB1_GRP1_PERIPH_TIM3 (*) LL_APB1_GRP1_PERIPH_TIM4 (*) LL_APB1_GRP1_PERIPH_TIM5 (*) LL_APB1_GRP1_PERIPH_TIM6 LL_APB1_GRP1_PERIPH_TIM7 LL_APB1_GRP1_PERIPH_LCD (*) LL_APB1_GRP1_PERIPH_RTCAPB (*) LL_APB1_GRP1_PERIPH_WWDG LL_APB1_GRP1_PERIPH_SPI2 (*) LL_APB1_GRP1_PERIPH_SPI3 LL_APB1_GRP1_PERIPH_USART2 LL_APB1_GRP1_PERIPH_USART3 (*) LL_APB1_GRP1_PERIPH_UART4 (*) LL_APB1_GRP1_PERIPH_UART5 (*) LL_APB1_GRP1_PERIPH_I2C1 LL_APB1_GRP1_PERIPH_I2C2 (*) LL_APB1_GRP1_PERIPH_I2C3 LL_APB1_GRP1_PERIPH_CRS (*) LL_APB1_GRP1_PERIPH_CAN1 LL_APB1_GRP1_PERIPH_CAN2 (*) LL_APB1_GRP1_PERIPH_USB (*) LL_APB1_GRP1_PERIPH_PWR LL_APB1_GRP1_PERIPH_DAC1 LL_APB1_GRP1_PERIPH_OPAMP LL_APB1_GRP1_PERIPH_LPTIM1 (*) value not defined in all devices.

## Returns
State of Periphs (1 or 0).

## Registers it touches
- [[RCC_APB1ENR1.LPTIM1EN]] (`APB1ENR1` `LPTIM1EN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
