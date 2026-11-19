---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 3af226c6d704
---
# SPI1_SR.RXNE

**Receive buffer not empty**

| | |
|---|---|
| Register | [[SPI1_SR]] |
| Bits | `[0]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_SR_RXNE`, `SPI_SR_RXNE_Msk`, `SPI_SR_RXNE_Pos` |

## In C
```c
SPI1->SR |= SPI_SR_RXNE;    // set
SPI1->SR &= ~SPI_SR_RXNE;   // clear
if (SPI1->SR & SPI_SR_RXNE) { }  // test
```

## Driver functions that use it
[[LL_SPI_IsActiveFlag_RXNE]]

## Related
- [[SPI1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
