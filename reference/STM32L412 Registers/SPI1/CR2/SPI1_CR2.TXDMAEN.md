---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 81c9ba30a13f
---
# SPI1_CR2.TXDMAEN

**Tx buffer DMA enable**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR2_TXDMAEN`, `SPI_CR2_TXDMAEN_Msk`, `SPI_CR2_TXDMAEN_Pos` |

## In C
```c
SPI1->CR2 |= SPI_CR2_TXDMAEN;    // set
SPI1->CR2 &= ~SPI_CR2_TXDMAEN;   // clear
if (SPI1->CR2 & SPI_CR2_TXDMAEN) { }  // test
```

## Driver functions that use it
[[LL_SPI_DisableDMAReq_TX]], [[LL_SPI_EnableDMAReq_TX]], [[LL_SPI_IsEnabledDMAReq_TX]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
