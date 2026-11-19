---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: d788fc626c1b
---
# I2C1_OAR1.OA1EN

**Own Address 1 enable**

| | |
|---|---|
| Register | [[I2C1_OAR1]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_OAR1_OA1EN`, `I2C_OAR1_OA1EN_Msk`, `I2C_OAR1_OA1EN_Pos` |

## In C
```c
I2C1->OAR1 |= I2C_OAR1_OA1EN;    // set
I2C1->OAR1 &= ~I2C_OAR1_OA1EN;   // clear
if (I2C1->OAR1 & I2C_OAR1_OA1EN) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableOwnAddress1]], [[LL_I2C_EnableOwnAddress1]], [[LL_I2C_IsEnabledOwnAddress1]]

## Related
- [[I2C1_OAR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
