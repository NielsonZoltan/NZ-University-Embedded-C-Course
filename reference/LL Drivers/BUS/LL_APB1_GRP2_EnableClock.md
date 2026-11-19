---
tags: [reference, function, ll, module-bus]
status: stub
gen: 3d0d1d6dae0d
---
# LL_APB1_GRP2_EnableClock

**Enable APB1 peripherals clock.**

```c
void LL_APB1_GRP2_EnableClock(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_APB1_GRP2_PERIPH_LPUART1 LL_APB1_GRP2_PERIPH_I2C4 (*) LL_APB1_GRP2_PERIPH_SWPMI1 (*) LL_APB1_GRP2_PERIPH_LPTIM2 (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_APB1ENR2.LPTIM2EN]] (`APB1ENR2` `LPTIM2EN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
