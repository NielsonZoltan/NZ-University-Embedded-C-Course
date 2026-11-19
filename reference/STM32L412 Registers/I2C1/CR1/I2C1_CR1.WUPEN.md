---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 8f4d5614bc75
---
# I2C1_CR1.WUPEN

**Wakeup from STOP enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[18]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_WUPEN`, `I2C_CR1_WUPEN_Msk`, `I2C_CR1_WUPEN_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_WUPEN;    // set
I2C1->CR1 &= ~I2C_CR1_WUPEN;   // clear
if (I2C1->CR1 & I2C_CR1_WUPEN) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableWakeUpFromStop]], [[LL_I2C_EnableWakeUpFromStop]], [[LL_I2C_IsEnabledWakeUpFromStop]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
