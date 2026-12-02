---
tags: [reference, function, ll, module-spi]
status: stub
gen: c2f7730c941e
---
# LL_SPI_TransmitData8

**Write 8-Bits in the data register**

```c
void LL_SPI_TransmitData8(SPI_TypeDef *SPIx, uint8_t TxData);
```

## Parameters
- `SPIx`: SPI Instance
- `TxData`: Value between Min_Data=0x00 and Max_Data=0xFF

## Returns
None

## Registers it touches
- [[SPI1_DR.DR]] (`DR` `DR`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
