---
tags: [reference, function, ll, module-spi]
status: stub
gen: 886e52b1b6e8
---
# LL_SPI_DisableDMAReq_TX

**Disable DMA Tx**

```c
void LL_SPI_DisableDMAReq_TX(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Registers it touches
- [[SPI1_CR2.TXDMAEN]] (`CR2` `TXDMAEN`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
