---
tags: [reference, function, ll, module-spi]
status: stub
gen: f8dab339400c
---
# LL_SPI_SetCRCNext

**Set CRCNext to transfer CRC on the line**

```c
void LL_SPI_SetCRCNext(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Notes from ST
- This bit has to be written as soon as the last data is written in the SPIx_DR register.

## Registers it touches
- [[SPI1_CR1.CRCNEXT]] (`CR1` `CRCNEXT`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
