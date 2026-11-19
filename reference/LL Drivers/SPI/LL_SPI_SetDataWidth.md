---
tags: [reference, function, ll, module-spi]
status: stub
gen: c5ef778b48ae
---
# LL_SPI_SetDataWidth

**Set frame data width**

```c
void LL_SPI_SetDataWidth(SPI_TypeDef *SPIx, uint32_t DataWidth);
```

## Parameters
- `SPIx`: SPI Instance
- `DataWidth`: This parameter can be one of the following values: LL_SPI_DATAWIDTH_4BIT LL_SPI_DATAWIDTH_5BIT LL_SPI_DATAWIDTH_6BIT LL_SPI_DATAWIDTH_7BIT LL_SPI_DATAWIDTH_8BIT LL_SPI_DATAWIDTH_9BIT LL_SPI_DATAWIDTH_10BIT LL_SPI_DATAWIDTH_11BIT LL_SPI_DATAWIDTH_12BIT LL_SPI_DATAWIDTH_13BIT LL_SPI_DATAWIDTH_14BIT LL_SPI_DATAWIDTH_15BIT LL_SPI_DATAWIDTH_16BIT

## Returns
None

## Registers it touches
- [[SPI1_CR2.DS]] (`CR2` `DS`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
