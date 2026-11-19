---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 39371bd0b325
---
# I2C1_CR1.GCEN

**General call enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[19]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_GCEN`, `I2C_CR1_GCEN_Msk`, `I2C_CR1_GCEN_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_GCEN;    // set
I2C1->CR1 &= ~I2C_CR1_GCEN;   // clear
if (I2C1->CR1 & I2C_CR1_GCEN) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableGeneralCall]], [[LL_I2C_EnableGeneralCall]], [[LL_I2C_IsEnabledGeneralCall]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
