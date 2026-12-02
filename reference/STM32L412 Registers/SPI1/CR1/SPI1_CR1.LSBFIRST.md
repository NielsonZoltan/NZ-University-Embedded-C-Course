---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: b7acc5bb2fc4
---
# SPI1_CR1.LSBFIRST

**Frame format**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_LSBFIRST`, `SPI_CR1_LSBFIRST_Msk`, `SPI_CR1_LSBFIRST_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_LSBFIRST;    // set
SPI1->CR1 &= ~SPI_CR1_LSBFIRST;   // clear
if (SPI1->CR1 & SPI_CR1_LSBFIRST) { }  // test
```

## Driver functions that use it
[[LL_SPI_GetTransferBitOrder]], [[LL_SPI_SetTransferBitOrder]]

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
