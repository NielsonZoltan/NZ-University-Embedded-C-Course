---
tags: [reference, function, ll, module-bus]
status: stub
gen: a6bf982ae54b
---
# LL_AHB3_GRP1_DisableClock

**Disable AHB3 peripherals clock.**

```c
void LL_AHB3_GRP1_DisableClock(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_AHB3_GRP1_PERIPH_FMC (*) LL_AHB3_GRP1_PERIPH_QSPI (*) LL_AHB3_GRP1_PERIPH_OSPI1 (*) LL_AHB3_GRP1_PERIPH_OSPI2 (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_AHB3ENR]] (`AHB3ENR` `OSPI2EN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
