---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 0feee52081b5
---
# SPI1_CR1.BR

**Baud rate control**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[5:3]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_BR`, `SPI_CR1_BR_Msk`, `SPI_CR1_BR_Pos` |

## In C
```c
uint32_t v = (SPI1->CR1 & SPI_CR1_BR_Msk) >> SPI_CR1_BR_Pos;  // read
SPI1->CR1 = (SPI1->CR1 & ~SPI_CR1_BR_Msk) | (new_value << SPI_CR1_BR_Pos);  // write
```

## Driver functions that use it
[[LL_SPI_GetBaudRatePrescaler]], [[LL_SPI_SetBaudRatePrescaler]]

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
