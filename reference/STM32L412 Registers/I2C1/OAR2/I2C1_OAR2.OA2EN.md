---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: afbe8c77f729
---
# I2C1_OAR2.OA2EN

**Own Address 2 enable**

| | |
|---|---|
| Register | [[I2C1_OAR2]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_OAR2_OA2EN`, `I2C_OAR2_OA2EN_Msk`, `I2C_OAR2_OA2EN_Pos` |

## In C
```c
I2C1->OAR2 |= I2C_OAR2_OA2EN;    // set
I2C1->OAR2 &= ~I2C_OAR2_OA2EN;   // clear
if (I2C1->OAR2 & I2C_OAR2_OA2EN) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableOwnAddress2]], [[LL_I2C_EnableOwnAddress2]], [[LL_I2C_IsEnabledOwnAddress2]]

## Related
- [[I2C1_OAR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
