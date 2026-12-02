---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 240546158105
---
# I2C1_CR2.START

**Start generation**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_START`, `I2C_CR2_START_Msk`, `I2C_CR2_START_Pos` |

## In C
```c
I2C1->CR2 |= I2C_CR2_START;    // set
I2C1->CR2 &= ~I2C_CR2_START;   // clear
if (I2C1->CR2 & I2C_CR2_START) { }  // test
```

## Driver functions that use it
[[LL_I2C_GenerateStartCondition]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
