---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: d0177145019f
---
# I2C1_CR1.SBC

**Slave byte control**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_SBC`, `I2C_CR1_SBC_Msk`, `I2C_CR1_SBC_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_SBC;    // set
I2C1->CR1 &= ~I2C_CR1_SBC;   // clear
if (I2C1->CR1 & I2C_CR1_SBC) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableSlaveByteControl]], [[LL_I2C_EnableSlaveByteControl]], [[LL_I2C_IsEnabledSlaveByteControl]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
