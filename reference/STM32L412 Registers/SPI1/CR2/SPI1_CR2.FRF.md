---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: cad3d7b58393
---
# SPI1_CR2.FRF

**Frame format**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR2_FRF`, `SPI_CR2_FRF_Msk`, `SPI_CR2_FRF_Pos` |

## In C
```c
SPI1->CR2 |= SPI_CR2_FRF;    // set
SPI1->CR2 &= ~SPI_CR2_FRF;   // clear
if (SPI1->CR2 & SPI_CR2_FRF) { }  // test
```

## Driver functions that use it
[[LL_SPI_GetStandard]], [[LL_SPI_SetStandard]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
