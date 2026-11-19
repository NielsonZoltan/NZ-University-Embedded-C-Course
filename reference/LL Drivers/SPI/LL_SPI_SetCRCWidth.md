---
tags: [reference, function, ll, module-spi]
status: stub
gen: 2f7f17e94e21
---
# LL_SPI_SetCRCWidth

**Set CRC Length**

```c
void LL_SPI_SetCRCWidth(SPI_TypeDef *SPIx, uint32_t CRCLength);
```

## Parameters
- `SPIx`: SPI Instance
- `CRCLength`: This parameter can be one of the following values: LL_SPI_CRC_8BIT LL_SPI_CRC_16BIT

## Returns
None

## Notes from ST
- This bit should be written only when SPI is disabled (SPE = 0) for correct operation.

## Registers it touches
- [[SPI1_CR1]] (`CR1` `CRCL`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
