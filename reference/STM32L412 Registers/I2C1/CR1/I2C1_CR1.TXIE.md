---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: cf17689d4b99
---
# I2C1_CR1.TXIE

**TX Interrupt enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_TXIE`, `I2C_CR1_TXIE_Msk`, `I2C_CR1_TXIE_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_TXIE;    // set
I2C1->CR1 &= ~I2C_CR1_TXIE;   // clear
if (I2C1->CR1 & I2C_CR1_TXIE) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableIT_TX]], [[LL_I2C_EnableIT_TX]], [[LL_I2C_IsEnabledIT_TX]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
