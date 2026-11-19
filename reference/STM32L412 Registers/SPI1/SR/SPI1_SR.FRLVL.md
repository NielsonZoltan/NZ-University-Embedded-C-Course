---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: e0e6512ab346
---
# SPI1_SR.FRLVL

**FIFO reception level**

| | |
|---|---|
| Register | [[SPI1_SR]] |
| Bits | `[10:9]` (2 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_SR_FRLVL`, `SPI_SR_FRLVL_Msk`, `SPI_SR_FRLVL_Pos` |

## In C
```c
uint32_t v = (SPI1->SR & SPI_SR_FRLVL_Msk) >> SPI_SR_FRLVL_Pos;  // read
SPI1->SR = (SPI1->SR & ~SPI_SR_FRLVL_Msk) | (new_value << SPI_SR_FRLVL_Pos);  // write
```

## Driver functions that use it
[[LL_SPI_GetRxFIFOLevel]]

## Related
- [[SPI1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
