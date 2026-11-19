---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: c58155208e19
---
# I2C1_CR1.ADDRIE

**Address match interrupt enable (slave only)**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_ADDRIE`, `I2C_CR1_ADDRIE_Msk`, `I2C_CR1_ADDRIE_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_ADDRIE;    // set
I2C1->CR1 &= ~I2C_CR1_ADDRIE;   // clear
if (I2C1->CR1 & I2C_CR1_ADDRIE) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableIT_ADDR]], [[LL_I2C_EnableIT_ADDR]], [[LL_I2C_IsEnabledIT_ADDR]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
