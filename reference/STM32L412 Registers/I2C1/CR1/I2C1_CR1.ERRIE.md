---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 5871f1e54668
---
# I2C1_CR1.ERRIE

**Error interrupts enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_ERRIE`, `I2C_CR1_ERRIE_Msk`, `I2C_CR1_ERRIE_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_ERRIE;    // set
I2C1->CR1 &= ~I2C_CR1_ERRIE;   // clear
if (I2C1->CR1 & I2C_CR1_ERRIE) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableIT_ERR]], [[LL_I2C_EnableIT_ERR]], [[LL_I2C_IsEnabledIT_ERR]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
