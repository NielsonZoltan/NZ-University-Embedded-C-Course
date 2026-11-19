---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 90be1b82bacd
---
# SPI1_SR.MODF

**Mode fault**

| | |
|---|---|
| Register | [[SPI1_SR]] |
| Bits | `[5]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_SR_MODF`, `SPI_SR_MODF_Msk`, `SPI_SR_MODF_Pos` |

## In C
```c
SPI1->SR |= SPI_SR_MODF;    // set
SPI1->SR &= ~SPI_SR_MODF;   // clear
if (SPI1->SR & SPI_SR_MODF) { }  // test
```

## Driver functions that use it
[[LL_SPI_ClearFlag_MODF]], [[LL_SPI_IsActiveFlag_MODF]]

## Related
- [[SPI1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
