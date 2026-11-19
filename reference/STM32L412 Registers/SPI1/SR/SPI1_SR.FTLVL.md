---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 5f8e49b58a75
---
# SPI1_SR.FTLVL

**FIFO transmission level**

| | |
|---|---|
| Register | [[SPI1_SR]] |
| Bits | `[12:11]` (2 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_SR_FTLVL`, `SPI_SR_FTLVL_Msk`, `SPI_SR_FTLVL_Pos` |

## In C
```c
uint32_t v = (SPI1->SR & SPI_SR_FTLVL_Msk) >> SPI_SR_FTLVL_Pos;  // read
SPI1->SR = (SPI1->SR & ~SPI_SR_FTLVL_Msk) | (new_value << SPI_SR_FTLVL_Pos);  // write
```

## Driver functions that use it
[[LL_SPI_GetTxFIFOLevel]]

## Related
- [[SPI1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
