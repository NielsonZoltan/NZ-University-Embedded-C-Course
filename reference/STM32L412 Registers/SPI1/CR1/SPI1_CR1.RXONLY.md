---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: b5a0c9b3eb5c
---
# SPI1_CR1.RXONLY

**Receive only**

| | |
|---|---|
| Register | [[SPI1_CR1]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR1_RXONLY`, `SPI_CR1_RXONLY_Msk`, `SPI_CR1_RXONLY_Pos` |

## In C
```c
SPI1->CR1 |= SPI_CR1_RXONLY;    // set
SPI1->CR1 &= ~SPI_CR1_RXONLY;   // clear
if (SPI1->CR1 & SPI_CR1_RXONLY) { }  // test
```

## Related
- [[SPI1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
