---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: fc651a1f8258
---
# SPI1_DR.DR

**Data register**

| | |
|---|---|
| Register | [[SPI1_DR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_DR_DR`, `SPI_DR_DR_Msk`, `SPI_DR_DR_Pos` |

## In C
```c
uint32_t v = (SPI1->DR & SPI_DR_DR_Msk) >> SPI_DR_DR_Pos;  // read
SPI1->DR = (SPI1->DR & ~SPI_DR_DR_Msk) | (new_value << SPI_DR_DR_Pos);  // write
```

## Driver functions that use it
[[LL_SPI_DMA_GetRegAddr]], [[LL_SPI_ReceiveData16]], [[LL_SPI_ReceiveData8]], [[LL_SPI_TransmitData16]], [[LL_SPI_TransmitData8]]

## Related
- [[SPI1_DR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
