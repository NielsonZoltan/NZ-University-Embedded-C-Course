---
tags: [reference, function, ll, module-spi]
status: stub
gen: db8f4b203663
---
# LL_SPI_GetRxFIFOThreshold

**Get threshold of RXFIFO that triggers an RXNE event**

```c
uint32_t LL_SPI_GetRxFIFOThreshold(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[SPI1_CR2.FRXTH]] (`CR2` `FRXTH`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
