---
tags: [reference, function, ll, module-spi]
status: stub
gen: 4a7385a2b38f
---
# LL_SPI_StructInit

**Set each @ref LL_SPI_InitTypeDef field to default value.**

```c
void LL_SPI_StructInit(LL_SPI_InitTypeDef *SPI_InitStruct);
```

## Parameters
- `SPI_InitStruct`: pointer to a @ref LL_SPI_InitTypeDef structure whose fields will be set to default values.

## Returns
None

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.c`
