---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 5538fdcdb951
---
# SPI1_CR1.BIDIOE

**Output enable in bidirectional mode**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_BIDIOE`, `SPI_CR1_BIDIOE_Msk`, `SPI_CR1_BIDIOE_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_BIDIOE;    // set
SPI1->CR1 &= ~SPI_CR1_BIDIOE;   // clear
if (SPI1->CR1 & SPI_CR1_BIDIOE) { }  // test
```

## Driver functions that use it
[[LL_SPI_GetTransferDirection]], [[LL_SPI_SetTransferDirection]]

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
