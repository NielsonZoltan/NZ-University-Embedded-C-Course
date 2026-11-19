---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: a0f29737e465
---
# SPI1_CR2.DS

**Data size**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[11:8]` (4 bits) |
| Access | read-write |
| Reset value | `7` (`0x7`) |
| CMSIS macros | `SPI_CR2_DS`, `SPI_CR2_DS_Msk`, `SPI_CR2_DS_Pos` |

## In C
```c
uint32_t v = (SPI1->CR2 & SPI_CR2_DS_Msk) >> SPI_CR2_DS_Pos;  // read
SPI1->CR2 = (SPI1->CR2 & ~SPI_CR2_DS_Msk) | (new_value << SPI_CR2_DS_Pos);  // write
```

## Driver functions that use it
[[LL_SPI_GetDataWidth]], [[LL_SPI_SetDataWidth]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
