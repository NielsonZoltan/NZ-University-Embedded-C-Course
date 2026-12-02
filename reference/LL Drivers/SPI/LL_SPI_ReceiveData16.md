---
tags: [reference, function, ll, module-spi]
status: stub
gen: c23aada5835f
---
# LL_SPI_ReceiveData16

**Read 16-Bits in the data register**

```c
uint16_t LL_SPI_ReceiveData16(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
RxData Value between Min_Data=0x00 and Max_Data=0xFFFF

## Registers it touches
- [[SPI1_DR.DR]] (`DR` `DR`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
