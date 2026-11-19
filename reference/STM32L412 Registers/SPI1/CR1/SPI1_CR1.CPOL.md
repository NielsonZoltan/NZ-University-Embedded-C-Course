---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 0a9f5cb9f560
---
# SPI1_CR1.CPOL

**Clock polarity**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_CPOL`, `SPI_CR1_CPOL_Msk`, `SPI_CR1_CPOL_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_CPOL;    // set
SPI1->CR1 &= ~SPI_CR1_CPOL;   // clear
if (SPI1->CR1 & SPI_CR1_CPOL) { }  // test
```

## Driver functions that use it
[[LL_SPI_GetClockPolarity]], [[LL_SPI_SetClockPolarity]]

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
