---
tags: [reference, function, ll, module-spi]
status: stub
gen: 1bf196458089
---
# LL_SPI_IsActiveFlag_BSY

**Get busy flag**

```c
uint32_t LL_SPI_IsActiveFlag_BSY(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- The BSY flag is cleared under any one of the following conditions: -When the SPI is correctly disabled -When a fault is detected in Master mode (MODF bit set to 1) -In Master mode, when it finishes a data transmission and no new data is ready to be sent -In Slave mode, when the BSY flag is set to '0' for at least one SPI clock cycle between each data transfer.

## Registers it touches
- [[SPI1_SR.BSY]] (`SR` `BSY`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
