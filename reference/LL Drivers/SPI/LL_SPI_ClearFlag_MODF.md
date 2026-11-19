---
tags: [reference, function, ll, module-spi]
status: stub
gen: 8e5df50d2d7f
---
# LL_SPI_ClearFlag_MODF

**Clear mode fault error flag**

```c
void LL_SPI_ClearFlag_MODF(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Notes from ST
- Clearing this flag is done by a read access to the SPIx_SR register followed by a write access to the SPIx_CR1 register

## Registers it touches
- [[SPI1_SR.MODF]] (`SR` `MODF`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
