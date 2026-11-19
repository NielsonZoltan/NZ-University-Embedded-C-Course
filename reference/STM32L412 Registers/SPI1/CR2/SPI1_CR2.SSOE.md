---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 5edaad91be09
---
# SPI1_CR2.SSOE

**SS output enable**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR2_SSOE`, `SPI_CR2_SSOE_Msk`, `SPI_CR2_SSOE_Pos` |

## In C
```c
SPI1->CR2 |= SPI_CR2_SSOE;    // set
SPI1->CR2 &= ~SPI_CR2_SSOE;   // clear
if (SPI1->CR2 & SPI_CR2_SSOE) { }  // test
```

## Driver functions that use it
[[LL_SPI_GetNSSMode]], [[LL_SPI_SetNSSMode]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
