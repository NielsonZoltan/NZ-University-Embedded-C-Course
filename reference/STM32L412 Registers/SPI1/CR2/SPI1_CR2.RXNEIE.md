---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: c833fe2921b4
---
# SPI1_CR2.RXNEIE

**RX buffer not empty interrupt enable**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR2_RXNEIE`, `SPI_CR2_RXNEIE_Msk`, `SPI_CR2_RXNEIE_Pos` |

## In C
```c
SPI1->CR2 |= SPI_CR2_RXNEIE;    // set
SPI1->CR2 &= ~SPI_CR2_RXNEIE;   // clear
if (SPI1->CR2 & SPI_CR2_RXNEIE) { }  // test
```

## Driver functions that use it
[[LL_SPI_DisableIT_RXNE]], [[LL_SPI_EnableIT_RXNE]], [[LL_SPI_IsEnabledIT_RXNE]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
