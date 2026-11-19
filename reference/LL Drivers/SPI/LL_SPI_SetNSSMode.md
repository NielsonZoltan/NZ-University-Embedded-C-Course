---
tags: [reference, function, ll, module-spi]
status: stub
gen: 8905abe9627f
---
# LL_SPI_SetNSSMode

**Set NSS mode**

```c
void LL_SPI_SetNSSMode(SPI_TypeDef *SPIx, uint32_t NSS);
```

## Parameters
- `SPIx`: SPI Instance
- `NSS`: This parameter can be one of the following values: LL_SPI_NSS_SOFT LL_SPI_NSS_HARD_INPUT LL_SPI_NSS_HARD_OUTPUT

## Returns
None

## Notes from ST
- LL_SPI_NSS_SOFT Mode is not used in SPI TI mode.

## Registers it touches
- [[SPI1_CR2.SSOE]] (`CR2` `SSOE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
