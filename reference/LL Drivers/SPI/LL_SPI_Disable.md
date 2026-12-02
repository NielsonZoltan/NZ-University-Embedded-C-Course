---
tags: [reference, function, ll, module-spi]
status: stub
gen: cfef08fbddee
---
# LL_SPI_Disable

**Disable SPI peripheral**

```c
void LL_SPI_Disable(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Notes from ST
- When disabling the SPI, follow the procedure described in the Reference Manual.

## Registers it touches
- [[SPI1_CR1.SPE]] (`CR1` `SPE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
