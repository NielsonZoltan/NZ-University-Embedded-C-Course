---
tags: [reference, function, ll, module-spi]
status: stub
gen: 391fa53b7b9b
---
# LL_SPI_EnableNSSPulseMgt

**Enable NSS pulse management**

```c
void LL_SPI_EnableNSSPulseMgt(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Notes from ST
- This bit should not be changed when communication is ongoing. This bit is not used in SPI TI mode.

## Registers it touches
- [[SPI1_CR2.NSSP]] (`CR2` `NSSP`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
