---
tags: [reference, bitfield, stm32l412, spi]
status: stub
gen: 10117e5f5e98
---
# SPI1_CR2.ERRIE

**Error interrupt enable**

| | |
|---|---|
| Register | [[SPI1_CR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SPI_CR2_ERRIE`, `SPI_CR2_ERRIE_Msk`, `SPI_CR2_ERRIE_Pos` |

## In C
```c
SPI1->CR2 |= SPI_CR2_ERRIE;    // set
SPI1->CR2 &= ~SPI_CR2_ERRIE;   // clear
if (SPI1->CR2 & SPI_CR2_ERRIE) { }  // test
```

## Driver functions that use it
[[LL_SPI_DisableIT_ERR]], [[LL_SPI_EnableIT_ERR]], [[LL_SPI_IsEnabledIT_ERR]]

## Related
- [[SPI1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
