---
tags: [reference, function, ll, module-spi]
status: stub
gen: 2eeeb6bab9b9
---
# LL_SPI_DeInit

**De-initialize the SPI registers to their default reset values.**

```c
ErrorStatus LL_SPI_DeInit(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: SPI registers are de-initialized - ERROR: SPI registers are not de-initialized

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.c`
