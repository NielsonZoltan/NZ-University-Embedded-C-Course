---
tags: [reference, function, ll, module-spi]
status: stub
gen: d3826afbe7ab
---
# LL_SPI_SetMode

**Set SPI operation mode to Master or Slave**

```c
void LL_SPI_SetMode(SPI_TypeDef *SPIx, uint32_t Mode);
```

## Parameters
- `SPIx`: SPI Instance
- `Mode`: This parameter can be one of the following values: LL_SPI_MODE_MASTER LL_SPI_MODE_SLAVE

## Returns
None

## Notes from ST
- This bit should not be changed when communication is ongoing.

## Registers it touches
- [[SPI1_CR1.SSI]] (`CR1` `SSI`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
