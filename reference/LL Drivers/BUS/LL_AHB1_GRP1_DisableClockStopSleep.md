---
tags: [reference, function, ll, module-bus]
status: stub
gen: efb99776ded5
---
# LL_AHB1_GRP1_DisableClockStopSleep

**Disable AHB1 peripheral clocks in Sleep and Stop modes**

```c
void LL_AHB1_GRP1_DisableClockStopSleep(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_AHB1_GRP1_PERIPH_DMA1 LL_AHB1_GRP1_PERIPH_DMA2 LL_AHB1_GRP1_PERIPH_DMAMUX1 (*) LL_AHB1_GRP1_PERIPH_FLASH LL_AHB1_GRP1_PERIPH_SRAM1 LL_AHB1_GRP1_PERIPH_CRC LL_AHB1_GRP1_PERIPH_TSC LL_AHB1_GRP1_PERIPH_DMA2D (*) LL_AHB1_GRP1_PERIPH_GFXMMU (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_AHB1SMENR]] (`AHB1SMENR` `GFXMMUSMEN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
