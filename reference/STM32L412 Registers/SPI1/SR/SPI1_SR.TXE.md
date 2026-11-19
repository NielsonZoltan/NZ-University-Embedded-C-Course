---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: d3d2c18d0e6d
---
# SPI1_SR.TXE

**Transmit buffer empty**

| | |
|---|---|
| Register | [[SPI1_SR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `SPI_SR_TXE`, `SPI_SR_TXE_Msk`, `SPI_SR_TXE_Pos` |

## In C
```c
SPI1->SR |= SPI_SR_TXE;    // set
SPI1->SR &= ~SPI_SR_TXE;   // clear
if (SPI1->SR & SPI_SR_TXE) { }  // test
```

## Driver functions that use it
[[LL_SPI_IsActiveFlag_TXE]]

## Related
- [[SPI1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
