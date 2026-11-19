---
tags: [reference, function, ll, module-spi]
status: stub
gen: 47dd86c0db89
---
# LL_SPI_GetTransferDirection

**Get transfer direction mode**

```c
uint32_t LL_SPI_GetTransferDirection(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[SPI1_CR1.BIDIOE]] (`CR1` `BIDIOE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
