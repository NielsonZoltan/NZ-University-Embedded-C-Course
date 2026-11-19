---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: bc8d9cb73802
---
# I2C1_CR1.NACKIE

**Not acknowledge received interrupt enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_NACKIE`, `I2C_CR1_NACKIE_Msk`, `I2C_CR1_NACKIE_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_NACKIE;    // set
I2C1->CR1 &= ~I2C_CR1_NACKIE;   // clear
if (I2C1->CR1 & I2C_CR1_NACKIE) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableIT_NACK]], [[LL_I2C_EnableIT_NACK]], [[LL_I2C_IsEnabledIT_NACK]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
