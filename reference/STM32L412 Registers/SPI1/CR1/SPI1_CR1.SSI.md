---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 3a3195ebbdad
---
# SPI1_CR1.SSI

**Internal slave select**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_SSI`, `SPI_CR1_SSI_Msk`, `SPI_CR1_SSI_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_SSI;    // set
SPI1->CR1 &= ~SPI_CR1_SSI;   // clear
if (SPI1->CR1 & SPI_CR1_SSI) { }  // test
```

## Driver functions that use it
[[LL_SPI_GetMode]], [[LL_SPI_SetMode]]

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
