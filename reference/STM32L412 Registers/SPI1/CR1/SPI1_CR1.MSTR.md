---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 479621bb644d
---
# SPI1_CR1.MSTR

**Master selection**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_MSTR`, `SPI_CR1_MSTR_Msk`, `SPI_CR1_MSTR_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_MSTR;    // set
SPI1->CR1 &= ~SPI_CR1_MSTR;   // clear
if (SPI1->CR1 & SPI_CR1_MSTR) { }  // test
```

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
