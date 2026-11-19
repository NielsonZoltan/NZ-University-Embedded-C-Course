---
tags: [reference, function, ll, module-spi]
status: stub
gen: 506697761256
---
# LL_SPI_SetClockPolarity

**Set clock polarity**

```c
void LL_SPI_SetClockPolarity(SPI_TypeDef *SPIx, uint32_t ClockPolarity);
```

## Parameters
- `SPIx`: SPI Instance
- `ClockPolarity`: This parameter can be one of the following values: LL_SPI_POLARITY_LOW LL_SPI_POLARITY_HIGH

## Returns
None

## Notes from ST
- This bit should not be changed when communication is ongoing. This bit is not used in SPI TI mode.

## Registers it touches
- [[SPI1_CR1.CPOL]] (`CR1` `CPOL`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
