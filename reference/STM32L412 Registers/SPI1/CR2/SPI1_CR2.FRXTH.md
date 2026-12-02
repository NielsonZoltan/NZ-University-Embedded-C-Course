---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 39516504e413
---
# SPI1_CR2.FRXTH

**FIFO reception threshold**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR2_FRXTH`, `SPI_CR2_FRXTH_Msk`, `SPI_CR2_FRXTH_Pos` |

## In C
```c
SPI1->CR2 |= SPI_CR2_FRXTH;    // set
SPI1->CR2 &= ~SPI_CR2_FRXTH;   // clear
if (SPI1->CR2 & SPI_CR2_FRXTH) { }  // test
```

## Driver functions that use it
[[LL_SPI_GetRxFIFOThreshold]], [[LL_SPI_SetRxFIFOThreshold]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
