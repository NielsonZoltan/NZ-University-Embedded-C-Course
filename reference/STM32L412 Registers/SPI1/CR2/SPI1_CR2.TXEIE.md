---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 911dd0db4785
---
# SPI1_CR2.TXEIE

**Tx buffer empty interrupt enable**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR2_TXEIE`, `SPI_CR2_TXEIE_Msk`, `SPI_CR2_TXEIE_Pos` |

## In C
```c
SPI1->CR2 |= SPI_CR2_TXEIE;    // set
SPI1->CR2 &= ~SPI_CR2_TXEIE;   // clear
if (SPI1->CR2 & SPI_CR2_TXEIE) { }  // test
```

## Driver functions that use it
[[LL_SPI_DisableIT_TXE]], [[LL_SPI_EnableIT_TXE]], [[LL_SPI_IsEnabledIT_TXE]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
