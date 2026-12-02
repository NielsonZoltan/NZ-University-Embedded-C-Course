---
tags: [reference, function, ll, module-spi]
status: stub
gen: 1127d6ff7342
---
# LL_SPI_SetClockPhase

**Set clock phase**

```c
void LL_SPI_SetClockPhase(SPI_TypeDef *SPIx, uint32_t ClockPhase);
```

## Parameters
- `SPIx`: SPI Instance
- `ClockPhase`: This parameter can be one of the following values: LL_SPI_PHASE_1EDGE LL_SPI_PHASE_2EDGE

## Returns
None

## Notes from ST
- This bit should not be changed when communication is ongoing. This bit is not used in SPI TI mode.

## Registers it touches
- [[SPI1_CR1.CPHA]] (`CR1` `CPHA`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
