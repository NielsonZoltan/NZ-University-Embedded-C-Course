---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 444edd80ba44
---
# I2C1_CR2.ADD10

**10-bit addressing mode (master mode)**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_ADD10`, `I2C_CR2_ADD10_Msk`, `I2C_CR2_ADD10_Pos` |

## In C
```c
I2C1->CR2 |= I2C_CR2_ADD10;    // set
I2C1->CR2 &= ~I2C_CR2_ADD10;   // clear
if (I2C1->CR2 & I2C_CR2_ADD10) { }  // test
```

## Driver functions that use it
[[LL_I2C_GetMasterAddressingMode]], [[LL_I2C_SetMasterAddressingMode]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
