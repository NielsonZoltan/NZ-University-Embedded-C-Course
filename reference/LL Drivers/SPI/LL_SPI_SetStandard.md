---
tags: [reference, function, ll, module-spi]
status: stub
gen: db82367ffba3
---
# LL_SPI_SetStandard

**Set serial protocol used**

```c
void LL_SPI_SetStandard(SPI_TypeDef *SPIx, uint32_t Standard);
```

## Parameters
- `SPIx`: SPI Instance
- `Standard`: This parameter can be one of the following values: LL_SPI_PROTOCOL_MOTOROLA LL_SPI_PROTOCOL_TI

## Returns
None

## Notes from ST
- This bit should be written only when SPI is disabled (SPE = 0) for correct operation.

## Registers it touches
- [[SPI1_CR2.FRF]] (`CR2` `FRF`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
