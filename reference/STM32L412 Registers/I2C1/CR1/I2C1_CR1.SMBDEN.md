---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 671e6d38c3b1
---
# I2C1_CR1.SMBDEN

**SMBus Device Default address enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[21]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_SMBDEN`, `I2C_CR1_SMBDEN_Msk`, `I2C_CR1_SMBDEN_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_SMBDEN;    // set
I2C1->CR1 &= ~I2C_CR1_SMBDEN;   // clear
if (I2C1->CR1 & I2C_CR1_SMBDEN) { }  // test
```

## Driver functions that use it
[[LL_I2C_GetMode]], [[LL_I2C_SetMode]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
