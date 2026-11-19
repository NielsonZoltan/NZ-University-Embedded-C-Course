---
tags: [reference, function, ll, module-bus]
status: stub
gen: 5f129d37d318
---
# LL_AHB1_GRP1_IsEnabledClock

**Check if AHB1 peripheral clock is enabled or not**

```c
uint32_t LL_AHB1_GRP1_IsEnabledClock(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_AHB1_GRP1_PERIPH_DMA1 LL_AHB1_GRP1_PERIPH_DMA2 LL_AHB1_GRP1_PERIPH_DMAMUX1 (*) LL_AHB1_GRP1_PERIPH_FLASH LL_AHB1_GRP1_PERIPH_CRC LL_AHB1_GRP1_PERIPH_TSC LL_AHB1_GRP1_PERIPH_DMA2D (*) LL_AHB1_GRP1_PERIPH_GFXMMU (*) (*) value not defined in all devices.

## Returns
State of Periphs (1 or 0).

## Registers it touches
- [[RCC_AHB1ENR]] (`AHB1ENR` `GFXMMUEN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
