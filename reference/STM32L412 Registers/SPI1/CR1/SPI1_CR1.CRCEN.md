---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 301c9db79abd
---
# SPI1_CR1.CRCEN

**Hardware CRC calculation enable**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_CRCEN`, `SPI_CR1_CRCEN_Msk`, `SPI_CR1_CRCEN_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_CRCEN;    // set
SPI1->CR1 &= ~SPI_CR1_CRCEN;   // clear
if (SPI1->CR1 & SPI_CR1_CRCEN) { }  // test
```

## Driver functions that use it
[[LL_SPI_DisableCRC]], [[LL_SPI_EnableCRC]], [[LL_SPI_IsEnabledCRC]]

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
