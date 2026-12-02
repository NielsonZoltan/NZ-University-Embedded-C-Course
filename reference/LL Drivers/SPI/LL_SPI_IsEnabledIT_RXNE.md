---
tags: [reference, function, ll, module-spi]
status: stub
gen: 98ac7e10f79d
---
# LL_SPI_IsEnabledIT_RXNE

**Check if Rx buffer not empty interrupt is enabled**

```c
uint32_t LL_SPI_IsEnabledIT_RXNE(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[SPI1_CR2.RXNEIE]] (`CR2` `RXNEIE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
