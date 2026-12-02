---
tags: [reference, function, ll, module-bus]
status: stub
gen: ecb847cb0c7e
---
# LL_AHB3_GRP1_ReleaseReset

**Release AHB3 peripherals reset.**

```c
void LL_AHB3_GRP1_ReleaseReset(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_AHB2_GRP1_PERIPH_ALL LL_AHB3_GRP1_PERIPH_FMC (*) LL_AHB3_GRP1_PERIPH_QSPI (*) LL_AHB3_GRP1_PERIPH_OSPI1 (*) LL_AHB3_GRP1_PERIPH_OSPI2 (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_AHB3RSTR]] (`AHB3RSTR` `OSPI2RST`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
