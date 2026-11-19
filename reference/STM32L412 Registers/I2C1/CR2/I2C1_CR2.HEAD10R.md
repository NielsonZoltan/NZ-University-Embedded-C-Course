---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: f8558fd1e078
---
# I2C1_CR2.HEAD10R

**10-bit address header only read direction (master receiver mode)**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_HEAD10R`, `I2C_CR2_HEAD10R_Msk`, `I2C_CR2_HEAD10R_Pos` |

## In C
```c
I2C1->CR2 |= I2C_CR2_HEAD10R;    // set
I2C1->CR2 &= ~I2C_CR2_HEAD10R;   // clear
if (I2C1->CR2 & I2C_CR2_HEAD10R) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableAuto10BitRead]], [[LL_I2C_EnableAuto10BitRead]], [[LL_I2C_HandleTransfer]], [[LL_I2C_IsEnabledAuto10BitRead]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
