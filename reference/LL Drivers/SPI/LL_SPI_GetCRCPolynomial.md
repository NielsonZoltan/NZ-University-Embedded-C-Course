---
tags: [reference, function, ll, module-spi]
status: stub
gen: 4e3260699c1a
---
# LL_SPI_GetCRCPolynomial

**Get polynomial for CRC calculation**

```c
uint32_t LL_SPI_GetCRCPolynomial(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
Returned value is a number between Min_Data = 0x00 and Max_Data = 0xFFFF

## Registers it touches
- [[SPI1_CRCPR.CRCPOLY]] (`CRCPR` `CRCPOLY`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
