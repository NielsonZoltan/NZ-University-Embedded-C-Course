---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: f4753ee3918b
---
# SPI1_CR1.BIDIMODE

**Bidirectional data mode enable**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_BIDIMODE`, `SPI_CR1_BIDIMODE_Msk`, `SPI_CR1_BIDIMODE_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_BIDIMODE;    // set
SPI1->CR1 &= ~SPI_CR1_BIDIMODE;   // clear
if (SPI1->CR1 & SPI_CR1_BIDIMODE) { }  // test
```

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
