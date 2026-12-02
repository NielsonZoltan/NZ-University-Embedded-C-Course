---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: c2e9ae3c3f4a
---
# I2C1_CR2.SADD

**Slave address bit (master mode)**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[9:0]` (10 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_SADD`, `I2C_CR2_SADD_Msk`, `I2C_CR2_SADD_Pos` |

## In C
```c
uint32_t v = (I2C1->CR2 & I2C_CR2_SADD_Msk) >> I2C_CR2_SADD_Pos;  // read
I2C1->CR2 = (I2C1->CR2 & ~I2C_CR2_SADD_Msk) | (new_value << I2C_CR2_SADD_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_GetSlaveAddr]], [[LL_I2C_SetSlaveAddr]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
