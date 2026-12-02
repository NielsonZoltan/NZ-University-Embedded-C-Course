---
tags: [reference, function, ll, module-bus]
status: stub
gen: 769d2873ce2c
---
# LL_APB1_GRP2_ReleaseReset

**Release APB1 peripherals reset.**

```c
void LL_APB1_GRP2_ReleaseReset(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_APB1_GRP2_PERIPH_ALL LL_APB1_GRP2_PERIPH_LPUART1 LL_APB1_GRP2_PERIPH_I2C4 (*) LL_APB1_GRP2_PERIPH_SWPMI1 (*) LL_APB1_GRP2_PERIPH_LPTIM2 (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_APB1RSTR2.LPTIM2RST]] (`APB1RSTR2` `LPTIM2RST`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
