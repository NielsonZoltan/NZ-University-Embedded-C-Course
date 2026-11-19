---
tags: [reference, function, ll, module-bus]
status: stub
gen: 958f17899b21
---
# LL_APB1_GRP2_DisableClockStopSleep

**Disable APB1 peripheral clocks in Sleep and Stop modes**

```c
void LL_APB1_GRP2_DisableClockStopSleep(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_APB1_GRP2_PERIPH_LPUART1 LL_APB1_GRP2_PERIPH_I2C4 (*) LL_APB1_GRP2_PERIPH_SWPMI1 (*) LL_APB1_GRP2_PERIPH_LPTIM2 (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_APB1SMENR2.LPTIM2SMEN]] (`APB1SMENR2` `LPTIM2SMEN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
