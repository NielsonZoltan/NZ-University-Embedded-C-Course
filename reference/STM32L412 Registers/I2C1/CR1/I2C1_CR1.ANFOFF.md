---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 7b8c74fbf3cd
---
# I2C1_CR1.ANFOFF

**Analog noise filter OFF**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_ANFOFF`, `I2C_CR1_ANFOFF_Msk`, `I2C_CR1_ANFOFF_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_ANFOFF;    // set
I2C1->CR1 &= ~I2C_CR1_ANFOFF;   // clear
if (I2C1->CR1 & I2C_CR1_ANFOFF) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableAnalogFilter]], [[LL_I2C_EnableAnalogFilter]], [[LL_I2C_IsEnabledAnalogFilter]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
