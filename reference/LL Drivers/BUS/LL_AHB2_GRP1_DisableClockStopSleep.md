---
tags: [reference, function, ll, module-bus]
status: stub
gen: 91255833a611
---
# LL_AHB2_GRP1_DisableClockStopSleep

**Disable AHB2 peripheral clocks in Sleep and Stop modes**

```c
void LL_AHB2_GRP1_DisableClockStopSleep(uint32_t Periphs);
```

## Parameters
- `Periphs`: This parameter can be a combination of the following values: LL_AHB2_GRP1_PERIPH_GPIOA LL_AHB2_GRP1_PERIPH_GPIOB LL_AHB2_GRP1_PERIPH_GPIOC LL_AHB2_GRP1_PERIPH_GPIOD (*) LL_AHB2_GRP1_PERIPH_GPIOE (*) LL_AHB2_GRP1_PERIPH_GPIOF (*) LL_AHB2_GRP1_PERIPH_GPIOG (*) LL_AHB2_GRP1_PERIPH_GPIOH LL_AHB2_GRP1_PERIPH_GPIOI (*) LL_AHB2_GRP1_PERIPH_SRAM2 LL_AHB2_GRP1_PERIPH_SRAM3 (*) LL_AHB2_GRP1_PERIPH_OTGFS (*) LL_AHB2_GRP1_PERIPH_ADC LL_AHB2_GRP1_PERIPH_DCMI (*) LL_AHB2_GRP1_PERIPH_AES (*) LL_AHB2_GRP1_PERIPH_HASH (*) LL_AHB2_GRP1_PERIPH_RNG LL_AHB2_GRP1_PERIPH_OSPIM (*) LL_AHB2_GRP1_PERIPH_SDMMC1 (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_AHB2SMENR]] (`AHB2SMENR` `SDMMC1SMEN`)

## Related
- [[LL BUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_bus.h`
