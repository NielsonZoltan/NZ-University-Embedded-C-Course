---
tags: [reference, function, ll, module-spi]
status: stub
gen: 0ecfff7cc8e6
---
# LL_SPI_ClearFlag_FRE

**Clear frame format error flag**

```c
void LL_SPI_ClearFlag_FRE(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Notes from ST
- Clearing this flag is done by reading SPIx_SR register

## Registers it touches
- [[SPI1_SR]] (`SR` `FRE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
