---
tags: [reference, function, ll, module-spi]
status: stub
gen: a51c52562d28
---
# LL_SPI_GetStandard

**Get serial protocol used**

```c
uint32_t LL_SPI_GetStandard(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[SPI1_CR2.FRF]] (`CR2` `FRF`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
