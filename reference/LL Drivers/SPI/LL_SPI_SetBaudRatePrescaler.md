---
tags: [reference, function, ll, module-spi]
status: stub
gen: f63b5cc22ee7
---
# LL_SPI_SetBaudRatePrescaler

**Set baud rate prescaler**

```c
void LL_SPI_SetBaudRatePrescaler(SPI_TypeDef *SPIx, uint32_t BaudRate);
```

## Parameters
- `SPIx`: SPI Instance
- `BaudRate`: This parameter can be one of the following values: LL_SPI_BAUDRATEPRESCALER_DIV2 LL_SPI_BAUDRATEPRESCALER_DIV4 LL_SPI_BAUDRATEPRESCALER_DIV8 LL_SPI_BAUDRATEPRESCALER_DIV16 LL_SPI_BAUDRATEPRESCALER_DIV32 LL_SPI_BAUDRATEPRESCALER_DIV64 LL_SPI_BAUDRATEPRESCALER_DIV128 LL_SPI_BAUDRATEPRESCALER_DIV256

## Returns
None

## Notes from ST
- These bits should not be changed when communication is ongoing. SPI BaudRate = fPCLK/Prescaler.

## Registers it touches
- [[SPI1_CR1.BR]] (`CR1` `BR`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
