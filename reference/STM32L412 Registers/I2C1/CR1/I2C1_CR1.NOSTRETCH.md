---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 8f4139523d72
---
# I2C1_CR1.NOSTRETCH

**Clock stretching disable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_NOSTRETCH`, `I2C_CR1_NOSTRETCH_Msk`, `I2C_CR1_NOSTRETCH_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_NOSTRETCH;    // set
I2C1->CR1 &= ~I2C_CR1_NOSTRETCH;   // clear
if (I2C1->CR1 & I2C_CR1_NOSTRETCH) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableClockStretching]], [[LL_I2C_EnableClockStretching]], [[LL_I2C_IsEnabledClockStretching]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
