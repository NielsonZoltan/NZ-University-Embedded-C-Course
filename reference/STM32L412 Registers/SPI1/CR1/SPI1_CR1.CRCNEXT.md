---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 3a70cb78b46c
---
# SPI1_CR1.CRCNEXT

**CRC transfer next**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_CRCNEXT`, `SPI_CR1_CRCNEXT_Msk`, `SPI_CR1_CRCNEXT_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_CRCNEXT;    // set
SPI1->CR1 &= ~SPI_CR1_CRCNEXT;   // clear
if (SPI1->CR1 & SPI_CR1_CRCNEXT) { }  // test
```

## Driver functions that use it
[[LL_SPI_SetCRCNext]]

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
