---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 2e855b6a1fdd
---
# I2C1_CR1.PECEN

**PEC enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_PECEN`, `I2C_CR1_PECEN_Msk`, `I2C_CR1_PECEN_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_PECEN;    // set
I2C1->CR1 &= ~I2C_CR1_PECEN;   // clear
if (I2C1->CR1 & I2C_CR1_PECEN) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableSMBusPEC]], [[LL_I2C_EnableSMBusPEC]], [[LL_I2C_IsEnabledSMBusPEC]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
