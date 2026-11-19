---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 6a02fe4557c7
---
# SPI1_CR1.SSM

**Software slave management**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_SSM`, `SPI_CR1_SSM_Msk`, `SPI_CR1_SSM_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_SSM;    // set
SPI1->CR1 &= ~SPI_CR1_SSM;   // clear
if (SPI1->CR1 & SPI_CR1_SSM) { }  // test
```

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
