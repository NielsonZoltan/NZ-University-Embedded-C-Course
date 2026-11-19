---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 41dda790e24f
---
# I2C1_CR1.ALERTEN

**SMBUS alert enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_ALERTEN`, `I2C_CR1_ALERTEN_Msk`, `I2C_CR1_ALERTEN_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_ALERTEN;    // set
I2C1->CR1 &= ~I2C_CR1_ALERTEN;   // clear
if (I2C1->CR1 & I2C_CR1_ALERTEN) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableSMBusAlert]], [[LL_I2C_EnableSMBusAlert]], [[LL_I2C_IsEnabledSMBusAlert]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
