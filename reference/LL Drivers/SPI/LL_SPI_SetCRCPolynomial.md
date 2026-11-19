---
tags: [reference, function, ll, module-spi]
status: stub
gen: 47a1775224a7
---
# LL_SPI_SetCRCPolynomial

**Set polynomial for CRC calculation**

```c
void LL_SPI_SetCRCPolynomial(SPI_TypeDef *SPIx, uint32_t CRCPoly);
```

## Parameters
- `SPIx`: SPI Instance
- `CRCPoly`: This parameter must be a number between Min_Data = 0x00 and Max_Data = 0xFFFF

## Returns
None

## Registers it touches
- [[SPI1_CRCPR.CRCPOLY]] (`CRCPR` `CRCPOLY`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
