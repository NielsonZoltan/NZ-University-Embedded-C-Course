---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: fd941b0ff9c3
---
# I2C1_CR2.RELOAD

**NBYTES reload mode**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_RELOAD`, `I2C_CR2_RELOAD_Msk`, `I2C_CR2_RELOAD_Pos` |

## In C
```c
I2C1->CR2 |= I2C_CR2_RELOAD;    // set
I2C1->CR2 &= ~I2C_CR2_RELOAD;   // clear
if (I2C1->CR2 & I2C_CR2_RELOAD) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableReloadMode]], [[LL_I2C_EnableReloadMode]], [[LL_I2C_IsEnabledReloadMode]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
