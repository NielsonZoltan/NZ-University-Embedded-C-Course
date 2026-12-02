---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 8d426cadc5f9
---
# SPI1_CR2.NSSP

**NSS pulse management**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR2_NSSP`, `SPI_CR2_NSSP_Msk`, `SPI_CR2_NSSP_Pos` |

## In C
```c
SPI1->CR2 |= SPI_CR2_NSSP;    // set
SPI1->CR2 &= ~SPI_CR2_NSSP;   // clear
if (SPI1->CR2 & SPI_CR2_NSSP) { }  // test
```

## Driver functions that use it
[[LL_SPI_DisableNSSPulseMgt]], [[LL_SPI_EnableNSSPulseMgt]], [[LL_SPI_IsEnabledNSSPulse]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
