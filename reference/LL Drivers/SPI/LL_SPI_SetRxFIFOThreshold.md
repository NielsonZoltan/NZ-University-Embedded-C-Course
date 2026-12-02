---
tags: [reference, function, ll, module-spi]
status: stub
gen: 3bea1c0964c6
---
# LL_SPI_SetRxFIFOThreshold

**Set threshold of RXFIFO that triggers an RXNE event**

```c
void LL_SPI_SetRxFIFOThreshold(SPI_TypeDef *SPIx, uint32_t Threshold);
```

## Parameters
- `SPIx`: SPI Instance
- `Threshold`: This parameter can be one of the following values: LL_SPI_RX_FIFO_TH_HALF LL_SPI_RX_FIFO_TH_QUARTER

## Returns
None

## Registers it touches
- [[SPI1_CR2.FRXTH]] (`CR2` `FRXTH`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
