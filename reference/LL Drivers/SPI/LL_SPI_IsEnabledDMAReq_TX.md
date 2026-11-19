---
tags: [reference, function, ll, module-spi]
status: stub
gen: 601e7a9923e7
---
# LL_SPI_IsEnabledDMAReq_TX

**Check if DMA Tx is enabled**

```c
uint32_t LL_SPI_IsEnabledDMAReq_TX(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[SPI1_CR2.TXDMAEN]] (`CR2` `TXDMAEN`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
