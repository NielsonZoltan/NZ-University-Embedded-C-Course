---
tags: [reference, function, ll, module-bus]
status: stub
gen: 2c6d7e112bc0
---
# LL_APB1_GRP2_IsEnabledClock

**Check if APB1 peripheral clock is enabled or not**

```c
uint32_t LL_APB1_GRP2_IsEnabledClock(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_APB1_GRP2_PERIPH_LPUART1 LL_APB1_GRP2_PERIPH_I2C4 (*) LL_APB1_GRP2_PERIPH_SWPMI1 (*) LL_APB1_GRP2_PERIPH_LPTIM2 (*) value not defined in all devices.

## Returns
State of Periphs (1 or 0).

## Registers it touches
- [[RCC_APB1ENR2.LPTIM2EN]] (`APB1ENR2` `LPTIM2EN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
