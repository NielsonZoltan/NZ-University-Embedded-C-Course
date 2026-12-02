---
tags: [reference, function, ll, module-spi]
status: stub
gen: 46dfde95fd01
---
# LL_SPI_TransmitData16

**Write 16-Bits in the data register**

```c
void LL_SPI_TransmitData16(SPI_TypeDef *SPIx, uint16_t TxData);
```

## Parameters
- `SPIx`: SPI Instance
- `TxData`: Value between Min_Data=0x00 and Max_Data=0xFFFF

## Returns
None

## Registers it touches
- [[SPI1_DR.DR]] (`DR` `DR`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
