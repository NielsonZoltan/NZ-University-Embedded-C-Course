---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 1e31d4afd2a9
---
# I2C1_CR2.AUTOEND

**Automatic end mode (master mode)**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[25]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_AUTOEND`, `I2C_CR2_AUTOEND_Msk`, `I2C_CR2_AUTOEND_Pos` |

## In C
```c
I2C1->CR2 |= I2C_CR2_AUTOEND;    // set
I2C1->CR2 &= ~I2C_CR2_AUTOEND;   // clear
if (I2C1->CR2 & I2C_CR2_AUTOEND) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableAutoEndMode]], [[LL_I2C_EnableAutoEndMode]], [[LL_I2C_IsEnabledAutoEndMode]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
