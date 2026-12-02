---
tags: [reference, function, ll, module-spi]
status: stub
gen: dd2eb4908c63
---
# LL_SPI_IsActiveFlag_CRCERR

**Get CRC error flag**

```c
uint32_t LL_SPI_IsActiveFlag_CRCERR(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[SPI1_SR.CRCERR]] (`SR` `CRCERR`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
