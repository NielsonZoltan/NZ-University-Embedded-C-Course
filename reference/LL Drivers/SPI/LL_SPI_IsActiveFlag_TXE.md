---
tags: [reference, function, ll, module-spi]
status: stub
gen: 5e7ca1dc74b0
---
# LL_SPI_IsActiveFlag_TXE

**Check if Tx buffer is empty**

```c
uint32_t LL_SPI_IsActiveFlag_TXE(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[SPI1_SR.TXE]] (`SR` `TXE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
