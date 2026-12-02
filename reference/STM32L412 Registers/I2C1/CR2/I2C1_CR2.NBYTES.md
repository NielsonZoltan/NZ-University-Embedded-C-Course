---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 7a9e58231a87
---
# I2C1_CR2.NBYTES

**Number of bytes**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[23:16]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_NBYTES`, `I2C_CR2_NBYTES_Msk`, `I2C_CR2_NBYTES_Pos` |

## In C
```c
uint32_t v = (I2C1->CR2 & I2C_CR2_NBYTES_Msk) >> I2C_CR2_NBYTES_Pos;  // read
I2C1->CR2 = (I2C1->CR2 & ~I2C_CR2_NBYTES_Msk) | (new_value << I2C_CR2_NBYTES_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_GetTransferSize]], [[LL_I2C_SetTransferSize]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
