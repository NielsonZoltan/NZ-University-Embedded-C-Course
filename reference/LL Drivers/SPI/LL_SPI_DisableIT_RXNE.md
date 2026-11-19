---
tags: [reference, function, ll, module-spi]
status: stub
gen: 4be8ff633146
---
# LL_SPI_DisableIT_RXNE

**Disable Rx buffer not empty interrupt**

```c
void LL_SPI_DisableIT_RXNE(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Registers it touches
- [[SPI1_CR2.RXNEIE]] (`CR2` `RXNEIE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
