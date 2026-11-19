---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: d8301160fd91
---
# SPI1_SR.CRCERR

**CRC error flag**

| | |
|---|---|
| Register | [[SPI1_SR]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_SR_CRCERR`, `SPI_SR_CRCERR_Msk`, `SPI_SR_CRCERR_Pos` |

## In C
```c
SPI1->SR |= SPI_SR_CRCERR;    // set
SPI1->SR &= ~SPI_SR_CRCERR;   // clear
if (SPI1->SR & SPI_SR_CRCERR) { }  // test
```

## Driver functions that use it
[[LL_SPI_ClearFlag_CRCERR]], [[LL_SPI_IsActiveFlag_CRCERR]]

## Related
- [[SPI1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
