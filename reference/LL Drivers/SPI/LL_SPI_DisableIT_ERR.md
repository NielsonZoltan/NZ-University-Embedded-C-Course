---
tags: [reference, function, ll, module-spi]
status: stub
gen: bac390147ee1
---
# LL_SPI_DisableIT_ERR

**Disable error interrupt**

```c
void LL_SPI_DisableIT_ERR(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Notes from ST
- This bit controls the generation of an interrupt when an error condition occurs (CRCERR, OVR, MODF in SPI mode, FRE at TI mode).

## Registers it touches
- [[SPI1_CR2.ERRIE]] (`CR2` `ERRIE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
