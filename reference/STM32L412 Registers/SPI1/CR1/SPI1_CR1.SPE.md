---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: eafa519a2445
---
# SPI1_CR1.SPE

**SPI enable**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_SPE`, `SPI_CR1_SPE_Msk`, `SPI_CR1_SPE_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_SPE;    // set
SPI1->CR1 &= ~SPI_CR1_SPE;   // clear
if (SPI1->CR1 & SPI_CR1_SPE) { }  // test
```

## Driver functions that use it
[[LL_SPI_Disable]], [[LL_SPI_Enable]], [[LL_SPI_IsEnabled]]

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
