---
tags: [reference, function, ll, module-spi]
status: stub
gen: 324de2a20ac0
---
# LL_SPI_IsEnabledNSSPulse

**Check if NSS pulse is enabled**

```c
uint32_t LL_SPI_IsEnabledNSSPulse(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- This bit should not be changed when communication is ongoing. This bit is not used in SPI TI mode.

## Registers it touches
- [[SPI1_CR2.NSSP]] (`CR2` `NSSP`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
