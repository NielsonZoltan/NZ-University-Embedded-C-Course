---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 1aba272d0489
---
# I2C1_RXDR.RXDATA

**8-bit receive data**

| | |
|---|---|
| Register | [[I2C1_RXDR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_RXDR_RXDATA`, `I2C_RXDR_RXDATA_Msk`, `I2C_RXDR_RXDATA_Pos` |

## In C
```c
uint32_t v = (I2C1->RXDR & I2C_RXDR_RXDATA_Msk) >> I2C_RXDR_RXDATA_Pos;  // read
I2C1->RXDR = (I2C1->RXDR & ~I2C_RXDR_RXDATA_Msk) | (new_value << I2C_RXDR_RXDATA_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_DMA_GetRegAddr]], [[LL_I2C_ReceiveData8]]

## Related
- [[I2C1_RXDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
