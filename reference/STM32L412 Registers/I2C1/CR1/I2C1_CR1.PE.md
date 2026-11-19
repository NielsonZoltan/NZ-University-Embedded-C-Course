---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: fe6cab081cb2
---
# I2C1_CR1.PE

**Peripheral enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_PE`, `I2C_CR1_PE_Msk`, `I2C_CR1_PE_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_PE;    // set
I2C1->CR1 &= ~I2C_CR1_PE;   // clear
if (I2C1->CR1 & I2C_CR1_PE) { }  // test
```

## Driver functions that use it
[[LL_I2C_Disable]], [[LL_I2C_Enable]], [[LL_I2C_IsEnabled]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
